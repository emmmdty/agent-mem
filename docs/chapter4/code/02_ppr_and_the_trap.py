# offline-ok
"""第 4 章实验二。图上极小的分数从哪来？滤掉它们会改变召回吗？

    AGENT_MEM_EMBED_MODEL=fake python docs/chapter4/code/02_ppr_and_the_trap.py

离线 CPU 预计几秒。比较规则图的可达性、PPR 分数和融合后的前五名。
"""

from __future__ import annotations

import os
from statistics import mean

import networkx as nx

from minimem.eval import MINI_QUERIES, as_memory_items, recall_at_k
from minimem.graph import ENT, MEM, GraphMemory
from minimem.utils.embedding import get_embedder
from minimem.utils.metering import Meter

USER = "u_bench"
K = 5
PROJECT = next(q for q in MINI_QUERIES if q.qid == "q10")


def propagation(store: GraphMemory) -> None:
    print(store.stats(user_id=USER))
    for q in MINI_QUERIES:
        if q.qid in ("q10", "q11", "q14"):
            print(f"\n{q.qid} 规则抽到 {[e.name for e in store.extractor.extract(q.text)]}")
            print(store.explain(q.text, user_id=USER))

    # 只为展示距离读取内部图。用同一用户的真实节点 ID，不拿标注名 m06 当 ID。
    graph = store._graphs[USER]
    steps = nx.single_source_shortest_path_length(graph, (ENT, "项目"))
    hits = store.search(PROJECT.text, user_id=USER, k=K, mode="ppr")
    print("\nq10 关闭门槛的纯图结果，从「项目」出发数边")
    for h in hits:
        distance = steps.get((MEM, h.item.id), "不可达")
        print(
            f"  {h.item.metadata['rid']}  {h.score:.8f}  相对首名 {h.score / hits[0].score:.6f}  距离 {distance}"
        )


def compare_floors(store: GraphMemory) -> None:
    print("\n向量+图    全部 Recall@5   多跳   q10 前五名")
    for floor in (0.0, 0.001, 0.01, 0.1, 0.21, 0.5):
        store.ppr_floor_ratio = floor
        scores = {}
        rankings = {}
        for q in MINI_QUERIES:
            hits = store.search(q.text, user_id=USER, k=K)
            ids = [h.item.metadata["rid"] for h in hits]
            rankings[q.qid] = ids
            scores[q.qid] = recall_at_k(ids, q.gold, K)
        if floor == 0:
            baseline, original = scores, rankings
        multi = mean(scores[q.qid] for q in MINI_QUERIES if q.capability == "多跳")
        mark = "（默认）" if floor == 0.01 else ""
        print(
            f"  {floor:<8} {mean(scores.values()):>10.1%} {multi:>8.1%}   {rankings[PROJECT.qid]}{mark}"
        )
        if floor == 0.01:
            print("    相对门槛 0，列表有变化", [i for i in rankings if rankings[i] != original[i]])
            print("    相对门槛 0，召回有变化", [i for i in scores if scores[i] != baseline[i]])


def main() -> None:
    embedder = get_embedder(os.getenv("AGENT_MEM_EMBED_MODEL") or "fake")
    print(f"第 4 章实验二 · PPR 传播与融合，编码器 {embedder.name}")
    store = GraphMemory(mode="hybrid", embedder=embedder, ppr_floor_ratio=0.0, meter=Meter())
    store.add_many(as_memory_items(), user_id=USER)
    propagation(store)
    compare_floors(store)
    print("""
读法
  规则抽到的词还要在图中找到同名节点才能作为种子。距离看边，别用分数猜跳数。
  有限次迭代可在不可达节点留下微小余量。RRF 按名次加分，微小余量也能改变排序。
  用 m07 的相对分数预测它会在哪一档被图通道过滤，再看融合结果里还有没有它。
  前五名换了顺序，召回可能不变。fake 下的门槛实验不能替其他编码器选参数。
""")


if __name__ == "__main__":
    main()
