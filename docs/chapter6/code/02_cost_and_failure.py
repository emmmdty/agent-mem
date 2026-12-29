# offline-ok
"""第 6 章实验二。笔记加工失败时，哪条证据会掉出前五？

    AGENT_MEM_EMBED_MODEL=fake python docs/chapter6/code/02_cost_and_failure.py

预计几秒。先核对同一批命中的原文与摘要用量，再用固定间隔模拟格式错误。
"""

from __future__ import annotations

import json
import math
import os

from minimem import VectorMemory
from minimem.agentic import AgenticMemory
from minimem.eval import MINI_QUERIES, as_memory_items, recall_at_k
from minimem.utils.embedding import get_embedder
from minimem.utils.llm import ScriptedLLM
from minimem.utils.metering import Meter
from minimem.utils.tokens import TokenCost, count_tokens

USER = "u_bench"
K = 5


def make_llm(meter: Meter, *, fail_every: int = 0) -> ScriptedLLM:
    """每隔指定次数让笔记加工返回非法 JSON，0 表示不制造错误。"""
    llm = ScriptedLLM(meter=meter, store_label="agentic")
    count = 0

    def note(prompt: str) -> str:
        nonlocal count
        count += 1
        if fail_every and count % fail_every == 0:
            return "抱歉，我需要更多上下文才能处理这条消息。"
        text = prompt.split("消息：", 1)[-1].strip()
        # 模拟「去掉寒暄」这个收益：截断到第一个句号
        summary = text.split("。")[0].removeprefix("你好，").removeprefix("对了，")
        return json.dumps(
            {"summary": summary, "keywords": [summary[:4]], "tags": ["临时"]},
            ensure_ascii=False,
        )

    def decide(prompt: str) -> str:
        return json.dumps({"action": "ADD", "target": None, "reason": "新信息"}, ensure_ascii=False)

    llm.register("加工成一条结构化记忆笔记", note)
    llm.register("判断新信息与已有记忆的关系", decide)
    return llm


def evaluate(store):
    """一次检索同时算两份正文，避免把候选变化算成摘要的收益。"""
    recalls, original, summaries = {}, 0, 0
    for q in MINI_QUERIES:
        hits = store.search(q.text, user_id=USER, k=K)
        ids = [h.item.metadata["rid"] for h in hits]
        recalls[q.qid] = recall_at_k(ids, q.gold, K)
        original += sum(count_tokens(h.content) for h in hits)
        summaries += sum(count_tokens(h.debug.get("summary") or h.content) for h in hits)
    return recalls, original, summaries


def break_even_queries(write_tokens: int, saved_per_query: float) -> int | None:
    """按相同 token 单价计算首次抵消写入开销的检索次数。"""
    if saved_per_query <= 0:
        return None
    return math.ceil(write_tokens / saved_per_query)


def part1_cost(embedder) -> None:
    print("\n第一部分 · 只数返回正文，不含提示、编号或答案")
    baseline = VectorMemory(embedder=embedder, mode="hybrid")
    baseline.add_many(as_memory_items(), user_id=USER)
    meter = Meter()
    agent = AgenticMemory(llm=make_llm(meter), embedder=embedder, meter=meter)
    agent.add_many(as_memory_items(), user_id=USER)
    bill = meter.summary()

    base_scores, base_text, _ = evaluate(baseline)
    scores, original, summaries = evaluate(agent)
    n = len(scores)
    print("  方案 | 平均召回@5 | 全部查询正文 token | 每题平均")
    for name, values, total in (
        ("混合检索，原文", base_scores, base_text),
        ("笔记检索，原文", scores, original),
        ("同一批命中，摘要", scores, summaries),
    ):
        print(f"  {name} | {sum(values.values()) / n:.1%} | {total} | {total / n:.3f}")
    notes = len(as_memory_items())
    calls = bill["llm_calls"]
    write_tokens = bill["tokens_total"]
    print(
        f"  {notes} 次加工 + {calls - notes} 次决策 = {calls} 次模拟调用，写入 {write_tokens} token"
    )
    print(f"  所有 token 按示例输入价估算 {TokenCost()(write_tokens, 0):.5f} 美元，未请求 API。")
    for label, total in (("改用笔记检索并传摘要", summaries), ("改用笔记检索仍传原文", original)):
        saved = (base_text - total) / n
        queries = break_even_queries(write_tokens, saved)
        result = "无法打平" if queries is None else f"至少检索 {queries} 次才打平"
        direction = "少用" if saved >= 0 else "多用"
        print(f"  {label}，相对混合检索每题{direction} {abs(saved):.3f} token，{result}。")


def part2_failure(embedder) -> None:
    print("\n第二部分 · 每组重新建库，失败时笔记摘要退回原文")
    reference = {}
    for interval in (0, 5, 2):
        meter = Meter()
        llm = make_llm(meter, fail_every=interval)
        store = AgenticMemory(llm=llm, embedder=embedder, meter=meter)
        store.add_many(as_memory_items(), user_id=USER)
        scores, _, _ = evaluate(store)
        stats = store.stats(user_id=USER)
        rate = stats["加工失败"] / stats["记忆数"]
        if interval == 0:
            reference = scores
        changed = [qid for qid, score in scores.items() if score != reference[qid]]
        print(
            f"  {rate:.0%} 加工失败 {stats['加工失败']}/{stats['记忆数']}，"
            f"平均召回@{K} {sum(scores.values()) / len(scores):.1%}，相比 0% 变化的题 {changed}"
        )
        for q in MINI_QUERIES:
            if q.qid not in {"q05", "q16"}:
                continue
            hits = store.search(q.text, user_id=USER, k=K)
            print(f"    {q.qid} 标注 {q.gold}，前五 {[h.item.metadata['rid'] for h in hits]}")
            # 扩大 k 也会扩大传播起点，先确认可比，再显示第六名。
            extended = store.search(q.text, user_id=USER, k=K + 1)
            if [(h.item.id, h.score) for h in hits] == [(h.item.id, h.score) for h in extended[:K]]:
                hits = extended
            else:
                print("      扩大 k 改变了前五名或分数，省略第六名。")
            for rank, hit in enumerate(hits[K - 1 :], K):
                print(
                    f"      第 {rank} 名 {hit.item.metadata['rid']} {hit.score:.6f} "
                    f"退回原文={hit.debug['degraded']} {hit.debug['summary']}"
                )


def main() -> None:
    embedder = get_embedder(os.getenv("AGENT_MEM_EMBED_MODEL") or "fake")
    print(f"第 6 章实验二 · 编码器 {embedder.name}，ScriptedLLM 模拟写入")
    part1_cost(embedder)
    part2_failure(embedder)
    print(
        """
读法：先看打平次数的比较对象。换检索器时，返回的记录也可能改变。
仅比较笔记检索的两行，才能看到同一批内容换成摘要省了多少 token。
再看 q05 和 q16 的第五名。格式错误会退回原文，连句号也可能影响哈希排名。
这里按固定顺序制造解析失败，无法估计真实模型的出错概率，也没测摘要是否属实。
"""
    )


if __name__ == "__main__":
    main()
