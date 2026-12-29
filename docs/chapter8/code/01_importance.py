# offline-ok
"""第 8 章实验一：给记忆打「重要性」分，值不值。

    AGENT_MEM_EMBED_MODEL=fake python docs/chapter8/code/01_importance.py

离线约 1 秒。使用本地句向量时，运行时间还包括加载模型。

第 1 章的 BufferMemory 用 recency + relevance 两项打分。
Generative Agents（UIST 2023）用的是三项：再加一个 **importance**——
让 LLM 给每条记忆打 1~10 分，重要的更容易被想起来。

这个实验回答两个问题：
  1. 加上 importance，检索会更好吗？
  2. 它值那笔钱吗（每条记忆一次 LLM 调用）？

答案都不是简单的「是」。
"""

from __future__ import annotations

import warnings

from minimem.eval import CAPABILITIES, MINI_MEMORIES, MINI_QUERIES, as_memory_items, recall_at_k
from minimem.skill import SkillMemory, rule_importance
from minimem.utils.embedding import FakeEmbedder, get_embedder
from minimem.utils.metering import Meter

USER = "u_bench"
K = 5


def part1_scores() -> None:
    print("\n  第一部分：规则版打分长什么样")
    print("  " + "-" * 66)
    print()
    samples = [m.text for m in MINI_MEMORIES[:3]] + [
        "我对花生过敏，点餐要特别注意。",
        "今天天气不错，中午在楼下吃的面。",
        "开会尽量安排在下午，我上午效率低。",
        "帮同事看了一段 SQL，有个 join 写错了。",
    ]
    for text in dict.fromkeys(samples):
        print(f"    {rule_importance(text):2d}  {text}")
    print(
        """
    这是**规则版**（正则匹配几类模式）。它存在有两个理由：
    一是让本章离线可跑；二是给 LLM 打分提供一个对照基线——
    **如果 LLM 打分不比这个简单规则强，那它就不值那笔钱。**
"""
    )


def part2_effect(embedder) -> None:
    print("\n  第二部分：加上 importance，检索变好了吗")
    print("  " + "-" * 66)

    print(f"    编码器 {embedder.name}，同一个 SkillMemory，k={K}，重要性由规则打分。")
    if isinstance(embedder, FakeEmbedder):
        print("    哈希向量只能演示排序变化，不能检验语义检索效果。")
    store = SkillMemory(embedder=embedder, meter=Meter())
    store.add_many(as_memory_items(), user_id=USER)
    rows = []
    example = next(q for q in MINI_QUERIES if q.capability == "多跳")
    examples = []
    for use_imp in (False, True):
        per: dict[str, list[float]] = {}
        for q in MINI_QUERIES:
            rids = [
                h.item.metadata.get("rid", "")
                for h in store.search(q.text, user_id=USER, k=K, use_importance=use_imp)
            ]
            per.setdefault(q.capability, []).append(recall_at_k(rids, q.gold, K))
            if q is example:
                examples.append(rids)
        allv = [v for vs in per.values() for v in vs]
        label = "三项打分（含重要性）" if use_imp else "两项打分（不含重要性）"
        rows.append((label, sum(allv) / len(allv), per))

    print(f"\n    {'配置':<24}{'总召回':>8}" + "".join(f"{c:>10}" for c in CAPABILITIES))
    print("    " + "-" * (32 + 10 * len(CAPABILITIES)))
    for label, total, per in rows:
        line = f"    {label:<24}{total:>7.1%}"
        for c in CAPABILITIES:
            line += f"{sum(per[c]) / len(per[c]):>9.0%} "
        print(line)

    change = (rows[1][1] - rows[0][1]) * 100
    print(f"\n    总召回变化 {change:+.1f} 个百分点。逐类对比同一批问题：")
    for capability in CAPABILITIES:
        before, after = (row[2][capability] for row in rows)
        delta = (sum(after) - sum(before)) / len(before) * 100
        print(f"      {capability}（{len(before)} 题）{delta:+.1f} 个百分点")

    print(f"\n    核对一题：{example.text} 需要 {', '.join(example.gold)}")
    for (label, _, _), hits in zip(rows, examples, strict=True):
        print(f"      {label}：{', '.join(hits)}，召回 {recall_at_k(hits, example.gold, K):.0%}")
    print("    拒答题没有标准证据，召回按约定记满分。模型会不会拒答要另测。")


def part3_cost() -> None:
    print("\n  第三部分：这笔钱花得值吗")
    print("  " + "-" * 66)

    n = len(MINI_MEMORIES)
    avg_len = sum(len(m.text) for m in MINI_MEMORIES) / n
    # 打分 prompt 模板约 120 token，加上记忆本身
    per_call_in = 120 + avg_len
    per_call_out = 20

    print(
        f"""
    规则版没有模型打分调用，仍需本地计算。

    假设改用 LLM，每条打分一次。以下按模板 120 token 加正文每字约 1 token 估算，未发请求。
      · {n} 条记忆 → {n} 次调用
      · 每次约 {per_call_in:.0f} 输入 + {per_call_out} 输出 token
      · 合计约 {n * (per_call_in + per_call_out):.0f} token

    折算到每万条记忆：约 {per_call_in + per_call_out:.1f} 万 token。

    读法：

    · 比较同一题的前 {K} 条记录。两组都没找回的证据，不能说是加分项挤掉的。
    · 只调整检索时是否加上重要性分，写入时两组共用同一份规则分数。
    · 读得越多，单次读取分摊的打分成本越低。还要看目标题能否多找回证据，
      才能决定是否付费。上表没有比较规则与真实模型的判断力。
"""
    )


def main() -> None:
    print("\n第 8 章实验一：重要性打分")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        embedder = get_embedder()
    part1_scores()
    part2_effect(embedder)
    part3_cost()


if __name__ == "__main__":
    main()
