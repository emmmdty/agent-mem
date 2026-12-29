# offline-ok
"""第 3 章实验三：同样取前五，合并消息能多找回多少证据？

    AGENT_MEM_EMBED_MODEL=fake python docs/chapter3/code/03_granularity.py

离线 CPU 约几秒。分别比较不限长度和只给 100 个估算 token 的结果。
"""

from __future__ import annotations

from statistics import mean

from minimem.base import MemoryItem, SearchResult
from minimem.eval import MINI_MEMORIES, MINI_QUERIES, precision_at_k, recall_at_k
from minimem.utils.embedding import get_embedder
from minimem.utils.metering import Meter
from minimem.utils.tokens import estimate_tokens
from minimem.vector import VectorMemory

USER = "u_bench"
K = 5
BUDGET = 100
QUESTIONS = [q for q in MINI_QUERIES if q.gold]


def group_messages(size: int) -> list[MemoryItem]:
    """按原顺序分组。保留原消息编号，评测时再展开。"""
    items = []
    for i in range(0, len(MINI_MEMORIES), size):
        chunk = MINI_MEMORIES[i : i + size]
        items.append(
            MemoryItem(
                "\n".join(c.text for c in chunk),
                kind="message" if size == 1 else "session",
                metadata={"rids": [c.rid for c in chunk]},
            )
        )
    return items


def pack(hits: list[SearchResult], budget: int | None = None) -> tuple[list[str], int]:
    """按排名装入完整分组。第一组放不下时也会停下，返回空列表。"""
    ids = []
    used = 0
    for hit in hits:
        cost = estimate_tokens(hit.content)
        if budget is not None and used + cost > budget:
            break
        ids.extend(hit.item.metadata["rids"])
        used += cost
    return ids, used


def evaluate(size: int, embedder) -> None:
    items = group_messages(size)
    store = VectorMemory(embedder=embedder, mode="hybrid", meter=Meter())
    store.add_many(items, user_id=USER)
    recalls, precisions, lengths, limited = [], [], [], []
    empty = 0
    for q in QUESTIONS:
        hits = store.search(q.text, user_id=USER, k=K)
        ids, used = pack(hits)
        recalls.append(recall_at_k(ids, q.gold))
        precisions.append(precision_at_k(ids, q.gold))
        lengths.append(used)

        kept, _ = pack(hits, BUDGET)
        limited.append(recall_at_k(kept, q.gold))
        empty += not kept

    print(
        f"  {size:>4}  {len(items):>6}  {mean(recalls):>10.1%}  {mean(precisions):>10.1%}"
        f"  {mean(lengths):>10.1f}  {mean(limited):>12.1%}  {empty:>8}"
    )


def main() -> None:
    embedder = get_embedder()
    print(f"\n第 3 章实验三：每次最多取 {K} 组，编码器 {embedder.name}，模式 hybrid")
    print(f"  只评有证据的 {len(QUESTIONS)} 题。按原消息算召回率和精确率，再对题目求平均。")
    print(f"  前三项指标不限长度，最后两项把同一批命中限制在 {BUDGET} 个估算 token 内。\n")
    print("  组长    组数      召回率      精确率   平均 token    限长召回率    空包题数")
    for size in (1, 3, 5, 10):
        evaluate(size, embedder)

    print("\n  读法")
    print("  每组十条时，全库只有三组。先看不限长度能带回多少原文，再查限长后有几题一组也装不下。")
    print("  这里按排名整组装入，超预算就停。若允许拆组或跳过长组，结果可能不同。")
    print("  只估算记忆正文，未计问题、提示词或回答。精确率只看编号是否在标注里。")


if __name__ == "__main__":
    main()
