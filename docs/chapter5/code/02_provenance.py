# offline-ok
"""第 5 章实验二。删除原文后，昨天的查询还能读到什么？

    python docs/chapter5/code/02_provenance.py

离线 CPU 约一秒。用两个用户的独立副本检查原文、历史事实和失效原因。
"""

from __future__ import annotations

from datetime import timedelta

from minimem.base import CrossUserAccessError
from minimem.eval import as_memory_items
from minimem.eval.dataset import BASE_DATE
from minimem.temporal import TemporalGraphMemory
from minimem.utils.embedding import FakeEmbedder

USER = "u_bench"
OTHER = "u_other"


def source_id(store: TemporalGraphMemory, rid: str, user: str) -> str:
    return next(i.id for i in store.all(user_id=user) if i.metadata["rid"] == rid)


def audit(store: TemporalGraphMemory) -> None:
    print("第一部分  哪条原文结束了星辰银行的任职记录？")
    items = {i.id: i for i in store.all(user_id=USER)}
    facts = {f.fid: f for f in store.all_facts(user_id=USER)}
    job = next(f for f in facts.values() if f.source_episode == source_id(store, "m02", USER))
    end = facts[job.invalidated_by]
    assert end.is_terminal and end.valid_from == job.valid_to
    for label, fact in [("任职依据", job), ("失效依据", end)]:
        item = items[fact.source_episode]
        print(f"  {label}  {fact.fid} ← {item.metadata['rid']}  {item.content}")
    print(f"  旧记录的 invalidated_by 指向 {end.fid}，结束日为 {job.valid_to:%m/%d}。")


def counts(store: TemporalGraphMemory, target: str, user: str) -> tuple[int, int, int, int]:
    """只统计指定用户和来源，避免相同文本在另一个账户里干扰结果。"""
    yesterday = BASE_DATE - timedelta(days=1)
    return (
        sum(i.id == target for i in store.all(user_id=user)),
        sum(f.source_episode == target for f in store.facts_at(user_id=user)),
        sum(f.source_episode == target for f in store.facts_at(yesterday, user_id=user)),
        sum(f.source_episode == target for f in store.all_facts(user_id=user)),
    )


def cascade_delete(store: TemporalGraphMemory) -> None:
    print("\n第二部分  删除 m11，依次查原文、7/30 有效事实、7/29 有效事实、全部派生事实")
    target = source_id(store, "m11", USER)
    other_target = source_id(store, "m11", OTHER)
    before = counts(store, target, USER)
    assert before == counts(store, other_target, OTHER) == (1, 1, 1, 1)
    print("  操作前           ", before)
    try:
        store.delete(target, user_id=OTHER)
    except CrossUserAccessError:
        print("  另一位用户按此编号删除，被拒绝。")
    else:
        raise AssertionError("跨用户删除没有被拒绝")
    assert store.purge_facts_of(target, user_id=OTHER) == 0
    assert counts(store, target, USER) == before

    store.delete(target, user_id=USER)
    after = counts(store, target, USER)
    print("  delete 后        ", after)
    assert after == (0, 0, 1, 1)
    assert store.purge_facts_of(target, user_id=USER) == 1
    purged = counts(store, target, USER)
    print("  purge_facts_of 后", purged)
    assert purged == (0, 0, 0, 0)
    assert store.purge_facts_of(target, user_id=USER) == 0
    other = counts(store, other_target, OTHER)
    print("  另一位用户的副本 ", other)
    assert other == before


def removed_cause(store: TemporalGraphMemory) -> None:
    print("\n第三部分  清掉离职通知，旧任职记录会自动恢复吗？")
    target = source_id(store, "m04", USER)
    store.delete(target, user_id=USER)
    assert store.purge_facts_of(target, user_id=USER) == 1
    facts = {f.fid: f for f in store.all_facts(user_id=USER)}
    old = next(f for f in facts.values() if f.source_episode == source_id(store, "m02", USER))
    assert old.valid_to == BASE_DATE - timedelta(days=13)
    assert old.invalidated_by and old.invalidated_by not in facts
    print(f"  m02 仍在 {old.valid_to:%m/%d} 结束，失效原因 {old.invalidated_by} 已无法回查。")


def main() -> None:
    store = TemporalGraphMemory(now=BASE_DATE, embedder=FakeEmbedder())
    for user in (USER, OTHER):
        store.add_many(as_memory_items(), user_id=user)
    audit(store)
    cascade_delete(store)
    removed_cause(store)
    print(
        "\n读法：四列只统计同一来源。查今天是零，查昨天仍可能是一。"
        "清除直接派生事实不会重算其他区间。这里只检查内存里的消息和事实，未检查备份、日志或其他副本。"
    )


if __name__ == "__main__":
    main()
