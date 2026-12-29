# offline-ok
"""第 3 章实验一：只换编码器，同义改写题的第一名会变吗？

    AGENT_MEM_EMBED_MODEL=fake python docs/chapter3/code/01_semantic_vs_literal.py

离线 CPU 约几秒。使用 fake 时第三组重复哈希对照，换成真实模型后再比较。
"""

from __future__ import annotations

from minimem import BufferMemory
from minimem.eval import CAPABILITIES, MINI_QUERIES, as_memory_items, recall_at_k
from minimem.utils.embedding import FakeEmbedder, get_embedder
from minimem.utils.metering import Meter
from minimem.vector import VectorMemory

USER = "u_bench"
K = 5


def evaluate(store, *, label: str) -> dict[str, object]:
    """跑一遍 MiniBench，返回总召回率与分能力召回率。"""
    per_capability: dict[str, list[float]] = {}
    overall: list[float] = []

    for q in MINI_QUERIES:
        hits = store.search(q.text, user_id=USER, k=K)
        retrieved = [h.item.metadata.get("rid", "") for h in hits]
        r = recall_at_k(retrieved, q.gold, K)
        overall.append(r)
        per_capability.setdefault(q.capability, []).append(r)

    return {
        "label": label,
        "recall": sum(overall) / len(overall),
        "by_capability": {c: sum(v) / len(v) for c, v in per_capability.items()},
    }


def main() -> None:
    print("\n第 3 章实验一：字面匹配 vs 哈希向量 vs 当前配置")
    print(f"数据：MiniBench 30 条记忆 / {len(MINI_QUERIES)} 个查询，k={K}\n")

    items = as_memory_items()

    configured_embedder = get_embedder()
    degraded = isinstance(configured_embedder, FakeEmbedder)
    configured_label = "配置组（fake）" if degraded else "Vector + 真实向量"
    if degraded:
        print("  ⚠️  当前配置使用 FakeEmbedder。第三组重复哈希对照，无法检验语义效果。")
        print("     要比较语义效果，请取消 fake 设置并按环境准备章节加载句向量模型。\n")
    else:
        print(f"  使用的句向量模型：{configured_embedder.name}（{configured_embedder.dim} 维）\n")

    stores = [
        ("BufferMemory（字面）", BufferMemory(recency_weight=0.0, meter=Meter())),
        (
            "Vector + fake（哈希）",
            VectorMemory(embedder=FakeEmbedder(), mode="dense", meter=Meter()),
        ),
        (configured_label, VectorMemory(embedder=configured_embedder, mode="dense", meter=Meter())),
    ]
    runs = []
    for label, store in stores:
        store.add_many(items, user_id=USER)
        runs.append(evaluate(store, label=label))

    # ---- 总表 ----
    print(f"  {'方案':<24}{'总召回率@5':>12}")
    print("  " + "-" * 38)
    for r in runs:
        print(f"  {r['label']:<24}{r['recall']:>11.1%}")

    # ---- 分能力 ----
    print(f"\n  分能力召回率@{K}")
    caps = list(CAPABILITIES)
    header = f"  {'能力':<10}" + "".join(f"{r['label'][:10]:>14}" for r in runs)
    print(header)
    print("  " + "-" * (10 + 14 * len(runs)))
    for cap in caps:
        cells = ""
        for r in runs:
            v = r["by_capability"].get(cap)
            cells += f"{v:>13.0%} " if v is not None else f"{'—':>14}"
        print(f"  {cap:<10}{cells}")

    # ---- k 敏感性：同一批方案，换个 k 就可能换个赢家 ----
    print("\n  换一个 k 会怎样（总召回率）")
    ks = [1, 3, 5, 10]
    print(f"  {'方案':<24}" + "".join(f"{f'k={k}':>10}" for k in ks))
    print("  " + "-" * (24 + 10 * len(ks)))
    for label, store in stores:
        cells = ""
        for k in ks:
            scores = [
                recall_at_k(
                    [
                        h.item.metadata.get("rid", "")
                        for h in store.search(q.text, user_id=USER, k=k)
                    ],
                    q.gold,
                    k,
                )
                for q in MINI_QUERIES
            ]
            cells += f"{sum(scores) / len(scores):>9.1%} "
        print(f"  {label:<24}{cells}")

    # ---- 逐题细看 ----
    print("\n  逐题细看：同义改写类（只取 top-1，最严格）")
    for q in MINI_QUERIES:
        if q.capability != "同义改写":
            continue
        print(f"\n    {q.qid} {q.text} 目标 {', '.join(q.gold)}")
        for label, store in stores:
            hits = store.search(q.text, user_id=USER, k=1)
            if not hits:
                print(f"      {label}：无结果")
                continue
            rid = hits[0].item.metadata["rid"]
            mark = "命中" if rid in q.gold else "未命中"
            print(f"      {label}：[{rid}] {hits[0].content}（{mark}）")

    print("\n  读法")
    if degraded:
        print("  两组哈希结果应一致。比较字面与哈希时，分词和相似度算法都变了。")
    else:
        print("  固定 k，对照哈希与当前编码器。先找发生变化的题，再回到原文核对证据。")
    print("  总表覆盖所有题，逐题表只列同义改写。第一名命中一条证据，仍可能漏掉另一条。")
    print("  拒答题没有标注证据，召回率按约定记 1，不能据此判断拒答能力。")


if __name__ == "__main__":
    main()
