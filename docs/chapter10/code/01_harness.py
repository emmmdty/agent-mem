# offline-ok
"""第 10 章实验一。拒答组召回满分，检索真的能识别没答案的题吗？

    AGENT_MEM_EMBED_MODEL=fake python docs/chapter10/code/01_harness.py

哈希对照预计几秒。主表沿用 EvalHarness，另用独立记忆库回放，避免干扰计时。
"""

from __future__ import annotations

from statistics import mean

from minimem import BufferMemory, VectorMemory
from minimem.eval import MINI_QUERIES, EvalHarness, as_memory_items, recall_at_k
from minimem.utils.embedding import FakeEmbedder, get_embedder
from minimem.utils.tokens import count_tokens

K = 5
USER = "u_eval"


def replay(min_score: float) -> None:
    """固定哈希混合检索，分别检查有证据题和拒答题。"""
    store = VectorMemory(embedder=FakeEmbedder(), mode="hybrid", min_score=min_score)
    store.add_many(as_memory_items(), user_id=USER)
    recalls, tokens, missed, empty, keywords = [], [], [], [], []

    print(f"\n  min_score={min_score}")
    for q in MINI_QUERIES:
        hits = store.search(q.text, user_id=USER, k=K)
        ids = [h.item.metadata["rid"] for h in hits]
        if q.should_abstain:
            empty.append(not hits)
        else:
            recalls.append(recall_at_k(ids, q.gold, K))
            tokens.append(sum(count_tokens(h.content) for h in hits))
            if not hits:
                missed.append(q.qid)
        matched = [kw for kw in q.answer_keywords if kw in "".join(h.content for h in hits)]
        if matched:
            keywords.append(q.qid)
        if q.should_abstain or q.qid in {"q10", "q14", "q16", "q24"}:
            print(f"  {q.qid} {q.text}  标注 {q.gold}  返回 {len(ids)} 条 {ids}  命中词 {matched}")
    print(f"  拒答题返回空列表 {sum(empty)}/{len(empty)}")
    print(
        f"  有证据题 {len(recalls)} 道，平均召回@{K} {mean(recalls):.1%}，"
        f"关键词命中 {len(keywords)}/{len(recalls)}，平均正文 token {mean(tokens):.1f}，"
        f"返回空列表的题 {missed}"
    )


def main() -> None:
    print("第 10 章实验一 · 固定哈希混合检索，先看 q18 血型与 q16 沟通偏好")
    for threshold in (0.0, 0.03):
        replay(threshold)

    embedder = get_embedder()
    print("\n  主表使用默认门槛，包含拒答题。")
    if isinstance(embedder, FakeEmbedder):
        print("  FakeEmbedder 仅验证流程，不能用哈希结果判断语义模型效果。")
        print("  vector-fake 和 vector-hybrid 都用哈希混合检索，vector-dense 只用哈希向量。")
    else:
        print(f"  dense、hybrid 使用 {embedder.name}，vector-fake 仍用哈希混合检索。")
    harness = EvalHarness(k=K, user_id=USER)
    results = harness.compare(
        {
            "buffer": lambda m: BufferMemory(meter=m),
            "vector-fake": lambda m: VectorMemory(embedder=FakeEmbedder(), meter=m),
            "vector-dense": lambda m: VectorMemory(embedder=embedder, mode="dense", meter=m),
            "vector-hybrid": lambda m: VectorMemory(embedder=embedder, mode="hybrid", meter=m),
        }
    )
    print(harness.table(results))
    print("\n  分能力召回率（拒答行的空标注按约定记满分）")
    print(harness.capability_table(results))
    print("\n  拒答题：检索层返回空结果的比例")
    for r in results:
        print(f"    {r.label:<20}{r.abstain_rate:>6.0%}")
    print(
        """
  读法：先查 q20 在哪一档开始返回空列表，再看 q16 有没有一起消失。
  主表的召回与 MRR 给空标注题记 1，准确列是检索精确率，可答只查任一关键词。
  ctx tok 只统计取回的正文。成本只计入账的模型调用，不含本地计算。
  本实验没有生成回答，无法判定模型是否拒答。门槛只供这组哈希数据对照。
"""
    )


if __name__ == "__main__":
    main()
