# offline-ok
"""第 3 章实验二：同一个项目编号，少写一个连字符会怎样？

    AGENT_MEM_EMBED_MODEL=fake python docs/chapter3/code/02_hybrid_search.py

离线 CPU 约几秒。先看编号题，再在 MiniBench 上比较两路检索与融合排名。
"""

from __future__ import annotations

from minimem.base import MemoryItem
from minimem.eval import CAPABILITIES, MINI_QUERIES, as_memory_items, mrr, recall_at_k
from minimem.utils.embedding import FakeEmbedder, get_embedder
from minimem.utils.metering import Meter
from minimem.vector import VectorMemory

USER = "u_bench"
K = 5


def make(embedder, mode, *, floor=0.5):
    store = VectorMemory(embedder=embedder, mode=mode, bm25_floor_ratio=floor, meter=Meter())
    store.add_many(as_memory_items(), user_id=USER)
    return store


def evaluate(store) -> tuple[float, float, dict[str, float]]:
    recalls, mrrs = [], []
    per_cap: dict[str, list[float]] = {}
    for q in MINI_QUERIES:
        hits = store.search(q.text, user_id=USER, k=K)
        rids = [h.item.metadata.get("rid", "") for h in hits]
        r = recall_at_k(rids, q.gold, K)
        recalls.append(r)
        mrrs.append(mrr(rids, q.gold))
        per_cap.setdefault(q.capability, []).append(r)
    return (
        sum(recalls) / len(recalls),
        sum(mrrs) / len(mrrs),
        {c: sum(v) / len(v) for c, v in per_cap.items()},
    )


def show_confusion(embedder) -> None:
    """直接看向量空间里 XR-2049 和 XR-2050 有多近。"""
    print("\n  比较三条完整消息的余弦相似度")
    a = "我负责的项目代号是 XR-2049，是个反欺诈模型。"
    b = "另一个项目 XR-2050 是做小微企业评分的，不归我管。"
    c = "我们家的猫叫毛毛，今年三岁了。"
    V = embedder.encode([a, b, c])
    print(f"    sim(XR-2049 那条, XR-2050 那条) = {float(V[0] @ V[1]):.3f}")
    print(f"    sim(XR-2049 那条, 猫那条)        = {float(V[0] @ V[2]):.3f}")

    q = "XR-2049 是什么项目？"
    qv = embedder.encode_one(q)
    sims = V @ qv
    print(f"\n    查询「{q}」对两条项目记忆的相似度：")
    print(f"      XR-2049 那条 = {float(sims[0]):.3f}")
    print(f"      XR-2050 那条 = {float(sims[1]):.3f}")
    print(f"      前者减后者 = {float(sims[0] - sims[1]):+.3f}")


def stress_test_identifiers(embedder) -> None:
    """保留库中的标准编号，只改查询里的写法。"""
    projects = [
        (f"XR-{2049 + i}", desc)
        for i, desc in enumerate(
            [
                "反欺诈模型",
                "小微企业评分",
                "对公授信审批",
                "个人消费贷风控",
                "供应链金融额度",
                "信用卡套现识别",
                "反洗钱可疑交易",
                "押品估值模型",
                "贷后预警",
                "客户分层标签",
                "征信数据治理",
                "风险偏好传导",
            ]
        )
    ]
    items = [
        MemoryItem(f"项目 {code} 是做{desc}的。", metadata={"rid": code}) for code, desc in projects
    ]

    print(f"\n  编号题：{len(projects)} 个项目，统计第一名命中数")
    print("  模式        原样查询    省略连字符    首个错例（查询 → 返回编号）")
    for mode in ("dense", "bm25", "hybrid"):
        store = VectorMemory(embedder=embedder, mode=mode, meter=Meter())
        store.add_many(items, user_id="u_stress")
        counts = []
        example = "无"
        for omit in (False, True):
            correct = 0
            for code, _ in projects:
                key = code.replace("-", "") if omit else code
                hits = store.search(f"{key} 是什么项目？", user_id="u_stress", k=1)
                found = hits[0].item.metadata["rid"] if hits else "无结果"
                if found == code:
                    correct += 1
                elif example == "无":
                    example = f"{key} → {found}"
            counts.append(f"{correct}/{len(projects)}")
        print(f"  {mode:<12}{counts[0]:<12}{counts[1]:<14}{example}")


def show_rrf_detail(store: VectorMemory) -> None:
    """从实际融合结果读出通道名次，保留未进入单路前五的候选。"""
    q = next(q for q in MINI_QUERIES if q.qid == "q07")
    print(f"\n  {q.text} 目标 {q.gold[0]}，横线表示该路没有投票。")
    print("  融合名次  编号  dense    bm25    RRF      消息")
    for rank, hit in enumerate(store.search(q.text, user_id=USER, k=K), 1):
        d = hit.debug["dense_rank"] or "—"
        b = hit.debug["bm25_rank"] or "—"
        rid = hit.item.metadata["rid"]
        print(f"  {rank:>4}      {rid}   {d:<9}{b:<8}{hit.score:.5f}  {hit.content}")


def ablate_bm25_floor(embedder) -> None:
    """同一题跟踪目标名次，便于解释总分相同的情况。"""
    q = next(q for q in MINI_QUERIES if q.qid == "q05")
    print(f"\n  改变 BM25 相对门槛，跟踪「{q.text}」的证据 {q.gold[0]}")
    print("  门槛    召回率@5    MRR@5    该题融合前五")
    for floor in (0.0, 0.1, 0.3, 0.5, 0.7):
        store = make(embedder, "hybrid", floor=floor)
        recall, rr, _ = evaluate(store)
        hits = store.search(q.text, user_id=USER, k=K)
        ids = " ".join(h.item.metadata["rid"] for h in hits)
        mark = "  ← 默认" if floor == 0.5 else ""
        print(f"  {floor:<8}{recall:<12.1%}{rr:<9.3f}{ids}{mark}")


def main() -> None:
    print("\n第 3 章实验二：dense / BM25 / hybrid")
    embedder = get_embedder()
    print(f"编码器：{embedder.name}")
    if isinstance(embedder, FakeEmbedder):
        print("  fake 用字符片段计算相似度，只能观察字面匹配与排名变化。")
    stress_test_identifiers(embedder)

    show_confusion(embedder)

    runs = []
    for mode in ("dense", "bm25", "hybrid"):
        store = make(embedder, mode)
        recall, mrr_score, per_cap = evaluate(store)
        latency = store._meter.summary(op="search")["latency_ms_mean"]  # noqa: SLF001
        runs.append((mode, recall, mrr_score, per_cap, latency))

    print(f"\n  {'模式':<10}{'召回率@5':>12}{'MRR@5':>10}{'检索延迟(ms)':>16}")
    print("  " + "-" * 48)
    for mode, recall, mrr_score, _, latency in runs:
        print(f"  {mode:<10}{recall:>11.1%}{mrr_score:>10.3f}{latency:>16.2f}")

    print("\n  分能力召回率@5")
    header = f"  {'能力':<10}" + "".join(f"{m:>10}" for m, *_ in runs)
    print(header)
    print("  " + "-" * (10 + 10 * len(runs)))
    for cap in CAPABILITIES:
        cells = ""
        for _, _, _, per_cap, _ in runs:
            v = per_cap.get(cap)
            cells += f"{v:>9.0%} " if v is not None else f"{'—':>10}"
        print(f"  {cap:<10}{cells}")

    show_rrf_detail(make(embedder, "hybrid"))
    ablate_bm25_floor(embedder)

    scores = {mode: (recall, rr) for mode, recall, rr, _, _ in runs}
    recall, rr = scores["hybrid"]
    print("\n  读法（差值按未舍入的分数计算，正数表示融合后更高，负数表示更低）")
    for mode in ("dense", "bm25"):
        r0, rr0 = scores[mode]
        print(
            f"  hybrid 减 {mode}：召回率 {(recall - r0) * 100:+.1f} 个百分点，MRR {rr - rr0:+.3f}"
        )
    print("  编号题只看第一名。若两次写法的结果不同，先核对分词和编号格式。")
    print("  MiniBench 取前五，召回率看证据找全了多少，MRR 看第一条证据排多高。")
    print("  空标注题的两项指标都记 1，无法据此判断系统会不会拒答。")
    print("  门槛只过滤 BM25 的低分项。总分相同时也要看同一道题的前五名。")


if __name__ == "__main__":
    main()
