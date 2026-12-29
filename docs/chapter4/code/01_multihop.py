# offline-ok
"""第 4 章实验一。找到项目代号后，能一起找回上线效果吗？

    AGENT_MEM_EMBED_MODEL=fake python docs/chapter4/code/01_multihop.py

离线 CPU 预计几秒。先看两道题的证据，再看同一向量通道加上图之后的变化。
"""

from __future__ import annotations

import os
from statistics import mean

from minimem import VectorMemory
from minimem.eval import CAPABILITIES, MINI_QUERIES, as_memory_items, recall_at_k
from minimem.graph import GraphMemory
from minimem.utils.embedding import get_embedder
from minimem.utils.metering import Meter

USER = "u_bench"
K = 5


def main() -> None:
    embedder = get_embedder(os.getenv("AGENT_MEM_EMBED_MODEL") or "fake")
    print(f"第 4 章实验一 · 多跳查询，编码器 {embedder.name}")
    graph = GraphMemory(mode="hybrid", embedder=embedder, meter=Meter())
    vector = VectorMemory(mode="hybrid", embedder=embedder, meter=Meter())
    for store in (vector, graph):
        store.add_many(as_memory_items(), user_id=USER)

    # 后三行共用同一张图、同一批向量，只切换读法。
    schemes = {
        "向量+BM25": (vector, "hybrid"),
        "仅向量": (graph, "dense"),
        "仅图": (graph, "ppr"),
        "向量+图": (graph, "hybrid"),
    }
    scores: dict[str, dict[str, float]] = {label: {} for label in schemes}
    for q in MINI_QUERIES:
        if q.capability == "多跳":
            print(f"\n{q.qid} {q.text}  需要 {q.gold}")
        for label, (store, mode) in schemes.items():
            hits = store.search(q.text, user_id=USER, k=K, mode=mode)
            ids = [h.item.metadata["rid"] for h in hits]
            score = recall_at_k(ids, q.gold, K)
            scores[label][q.qid] = score
            if q.capability == "多跳":
                missing = [rid for rid in q.gold if rid not in ids]
                print(f"  {label} {score:.0%}  返回 {ids}  缺 {missing}")

    print(f"\nRecall@{K}（逐题取平均）    " + "    ".join(schemes))
    for cap in ["全部", "有标注证据", *CAPABILITIES]:
        group = [
            q
            for q in MINI_QUERIES
            if cap in ("全部", q.capability) or (cap == "有标注证据" and q.gold)
        ]
        row = [mean(values[q.qid] for q in group) for values in scores.values()]
        print(f"{cap}（{len(group)} 题）  " + "    ".join(f"{v:7.1%}" for v in row))

    changed = [q.qid for q in MINI_QUERIES if scores["仅向量"][q.qid] != scores["向量+图"][q.qid]]
    print(f"\n在相同向量上加图，召回改变的题目 {changed}")
    print("""
读法
  q10 先查 m06 的代号，再查 m07 的效果。q11 没有图种子，留意向量补回了哪条。
  第一列含 BM25。要单独测加图的影响，比较「仅向量」和「向量+图」。
  空标注的拒答题按满分计，请另看有标注证据的行。命中证据不代表回答正确。
  fake 用哈希向量，只能检查流程。两道多跳题也不足以推断其他数据上的表现。
""")


if __name__ == "__main__":
    main()
