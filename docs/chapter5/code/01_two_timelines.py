# offline-ok
"""第 5 章实验一。7 月 15 日的住址，为什么隔天再查会变？

    python docs/chapter5/code/01_two_timelines.py

默认使用 fake，离线 CPU 约几秒。比较记录截止日、查询日和检索排名。
"""

from __future__ import annotations

import os
from datetime import datetime, timedelta
from statistics import mean, median
from time import perf_counter

from minimem.eval import MINI_QUERIES, as_memory_items, recall_at_k
from minimem.eval.dataset import BASE_DATE
from minimem.graph import GraphMemory
from minimem.temporal import TemporalGraphMemory
from minimem.utils.embedding import get_embedder
from minimem.utils.tokens import estimate_tokens

USER = "u_bench"
K = 5


def day(month: int, date: int) -> datetime:
    return BASE_DATE.replace(month=month, day=date)


def replay(cutoff: datetime) -> TemporalGraphMemory:
    """先截断消息流再写入，避免后来才听说的搬家提前结束旧住址。"""
    store = TemporalGraphMemory(now=cutoff, mode="ppr")
    messages = sorted(as_memory_items(), key=lambda item: item.created_at)
    store.add_many([m for m in messages if m.created_at <= cutoff], user_id=USER)
    return store


def values(store: TemporalGraphMemory, predicate: str, when: datetime) -> list[str]:
    return [f.object for f in store.facts_at(when, user_id=USER, predicate=predicate)]


def compare_cutoffs() -> None:
    print("第一部分  固定查询日 7/15，只改变能看到的消息")
    when = day(7, 15)
    early, late = replay(day(7, 19)), replay(day(7, 20))
    for view, expected in [(early, "枫林小区"), (late, "沿江花园")]:
        address = values(view, "居住地", when)
        print(f"  截至 {view.now():%m/%d}，推算 {when:%m/%d} 的住址为 {address}")
        assert address == [expected]
    # 错例：先让迟到消息关闭旧区间，再把迟到消息过滤掉。
    wrong = [
        f.object
        for f in late.facts_at(when, user_id=USER, predicate="居住地")
        if f.recorded_at <= early.now()
    ]
    print(f"  先写完再按记录日筛掉 7/20 的消息，7/15 只剩 {wrong}。旧区间已被改短。")
    assert not wrong


def part3_point_in_time(store: TemporalGraphMemory) -> None:
    print("\n第二部分  固定记录截止日 7/30，移动查询日")
    print("  消息  属性    值        记录日  生效日  结束日（当天不计）")
    sources = {i.id: i.metadata["rid"] for i in store.all(user_id=USER)}
    for fact in store.all_facts(user_id=USER):
        if fact.predicate not in ("居住地", "雇主"):
            continue
        end = fact.valid_to.strftime("%m/%d") if fact.valid_to else "未指定"
        print(
            f"  {sources[fact.source_episode]}  {fact.predicate}  {fact.object}  "
            f"{fact.recorded_at:%m/%d}  {fact.valid_from:%m/%d}  {end}"
            + ("  只结束旧值" if fact.is_terminal else "")
        )

    print("  查询日       雇主      居住地")
    for when, expected in [
        (BASE_DATE - timedelta(days=90), ["星辰银行"]),
        (day(7, 16), ["星辰银行"]),
        (day(7, 17), []),
        (day(8, 13), []),
        (day(8, 14), ["长风科技"]),
    ]:
        employers = values(store, "雇主", when)
        print(f"  {when:%Y-%m-%d}  雇主 {employers}  居住地 {values(store, '居住地', when)}")
        assert employers == expected
    assert values(store, "居住地", day(7, 12)) == ["枫林小区"]
    assert values(store, "居住地", day(7, 13)) == ["沿江花园"]
    today = values(store, "雇主", BASE_DATE)
    print(f"  今天 {BASE_DATE:%m/%d} 的雇主记录 {today}。未来的入职安排仍需确认。")
    assert today == []


def benchmark() -> None:
    embedder = get_embedder(os.getenv("AGENT_MEM_EMBED_MODEL") or "fake")
    print(f"\n第三部分  哪条证据掉出了前五？向量模型 {embedder.name}")
    question = next(q for q in MINI_QUERIES if q.qid == "q14")
    print(f"  {question.text}  目标 {question.gold}")
    scores = {}
    default_store = TemporalGraphMemory(now=BASE_DATE, embedder=embedder)
    for label, store in [
        ("图检索", GraphMemory(embedder=embedder)),
        ("时间层 ×1.0", TemporalGraphMemory(now=BASE_DATE, embedder=embedder, demote_invalid=1)),
        ("时间层 ×0.6", default_store),
    ]:
        store.add_many(as_memory_items(), user_id=USER)
        store.search(question.text, user_id=USER, k=K)  # 每组先预热一次
        recalls, with_gold, elapsed, lengths = {}, [], [], []
        for q in MINI_QUERIES:
            start = perf_counter()
            hits = store.search(q.text, user_id=USER, k=K)
            elapsed.append((perf_counter() - start) * 1000)
            ids = [h.item.metadata["rid"] for h in hits]
            lengths.append(estimate_tokens("\n".join(h.content for h in hits)))
            recalls[q.qid] = recall_at_k(ids, q.gold, K)
            if q.gold:
                with_gold.append(recalls[q.qid])
            if q.qid == question.qid:
                print(f"  {label}  {ids}  命中 {len(set(ids) & set(q.gold))}/{len(q.gold)}")
        scores[label] = recalls
        print(
            f"    全部 {len(recalls)} 题 {mean(recalls.values()):.1%}，"
            f"有证据的 {len(with_gold)} 题 {mean(with_gold):.1%}，"
            f"搜索中位数 {median(elapsed):.3f} ms，前五原文平均 {mean(lengths):.1f} 估算 token"
        )
    before, after = scores["时间层 ×1.0"], scores["时间层 ×0.6"]
    print("  改变降权系数后召回率变化的题", [qid for qid in before if before[qid] != after[qid]])
    print("\n第四部分  同一道雇主题，默认时间层实际拼出的上下文")
    context = default_store.answer_context(question.text, user_id=USER)
    print(context)
    print(f"  含日期、状态和事实摘要，共 {estimate_tokens(context)} 估算 token。")


def main() -> None:
    compare_cutoffs()
    part3_point_in_time(replay(BASE_DATE))
    benchmark()
    print(
        "\n读法：前两部分核对有效区间。后两部分测 Recall@5，空证据题按 1 计，"
        "搜索统一用基准日，未从问题推断日期。计时不含写入、摘要和生成。"
        "估算用量不等于账单，未评测模型回答。"
    )


if __name__ == "__main__":
    main()
