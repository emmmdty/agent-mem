# offline-ok
"""第 4 章实验三。多连一个项目会怎样？模拟抽取的用量花在哪一步？

    AGENT_MEM_EMBED_MODEL=fake python docs/chapter4/code/03_extraction_cost.py

离线 CPU 预计几秒。预设三元组只模拟调用流程，不能推断实际模型的质量、延迟或账单。
"""

from __future__ import annotations

import json
import os
from statistics import mean

from minimem.eval import MINI_MEMORIES, MINI_QUERIES, as_memory_items, recall_at_k
from minimem.graph import GraphMemory
from minimem.utils.embedding import Embedder, get_embedder
from minimem.utils.entities import LLMExtractor, RuleExtractor
from minimem.utils.llm import ScriptedLLM
from minimem.utils.metering import Meter
from minimem.utils.tokens import TokenCost
from minimem.vector import reciprocal_rank_fusion

USER = "u_bench"
K = 5

# 手工给部分记忆预设三元组。缺项时 LLMExtractor 会尝试规则抽取。
# 预设项包括规则版容易漏掉的名字，例如毛毛、灵山。
GOLD_TRIPLES: dict[str, list[tuple[str, str, str]]] = {
    "m01": [("用户", "叫", "小明")],
    "m02": [("小明", "就职于", "星辰银行"), ("小明", "职业", "信贷风控工程师")],
    "m03": [("团队", "负责", "对公授信审批模型")],
    "m04": [("小明", "即将离职", "星辰银行")],
    "m05": [("小明", "将入职", "长风科技"), ("小明", "新职位", "风控算法")],
    # 注意 ("XR-2049", "是", "项目") 这条：它把泛称「项目」也放进了图。
    # 末组保留这条关系，只撤掉 m08 的同类关系。
    "m06": [
        ("小明", "负责", "XR-2049"),
        ("XR-2049", "类型", "反欺诈模型"),
        ("XR-2049", "是", "项目"),
    ],
    "m07": [("XR-2049", "效果", "人工复核量下降四成")],
    "m08": [
        ("XR-2050", "类型", "小微企业评分"),
        ("XR-2050", "负责人", "非小明"),
        ("XR-2050", "是", "项目"),
    ],
    "m09": [("团队", "使用", "FeatBase"), ("FeatBase", "性质", "自研")],
    "m10": [("FeatBase", "实时特征延迟", "80 毫秒")],
    "m11": [("小明", "过敏原", "花生")],
    "m12": [("小明", "爱好", "爬山"), ("小明", "去过", "灵山")],
    "m13": [("小明", "养", "毛毛"), ("毛毛", "物种", "猫"), ("毛毛", "年龄", "三岁")],
    "m14": [("毛毛", "症状", "掉毛"), ("毛毛", "去过", "医院")],
    "m15": [("小明", "曾住", "枫林小区")],
    "m16": [("小明", "现住", "沿江花园")],
    "m24": [("小明", "上级", "李姐")],
    "m25": [("小赵", "角色", "实习生"), ("小赵", "负责", "数据标注")],
    "m26": [("李姐", "将调往", "总行")],
}


def make_scripted_llm(meter: Meter, *, link_other: bool = True) -> ScriptedLLM:
    """注册一个按记忆内容返回预设三元组的模拟器。"""
    llm = ScriptedLLM(meter=meter, store_label="graph")

    def handler(prompt: str) -> str:
        for rec in MINI_MEMORIES:
            if rec.text in prompt:
                triples = GOLD_TRIPLES.get(rec.rid, [])
                if rec.rid == "m08" and not link_other:
                    triples = [t for t in triples if t != ("XR-2050", "是", "项目")]
                return json.dumps(
                    {
                        "triples": [
                            {"subject": s, "predicate": p, "object": o} for s, p, o in triples
                        ]
                    },
                    ensure_ascii=False,
                )
        return '{"triples": []}'

    llm.register("抽取知识三元组", handler)
    return llm


def usage(meter: Meter, phase: str, cost: TokenCost) -> None:
    records = meter.filter(op="extract_triples")
    tin = sum(r.tokens_in for r in records)
    tout = sum(r.tokens_out for r in records)
    print(
        f"  {phase}  {len(records)} 次模拟调用，输入 {tin}，输出 {tout}，估算 ${cost(tin, tout):.6f}"
    )


def trace_project(store: GraphMemory, expected: list[str]) -> None:
    """沿用 k=5 时每通道的候选上限，展示第五名之外的排名。"""
    query = next(q.text for q in MINI_QUERIES if q.qid == "q10")
    channels = {}
    for mode in ("ppr", "dense"):
        hits = store.search(query, user_id=USER, k=max(4 * K, 20), mode=mode)
        channels[mode] = [h.item.metadata["rid"] for h in hits]
    fused = reciprocal_rank_fusion(channels, k=store.rrf_k, weights=store.weights)
    order = sorted(fused, key=fused.get, reverse=True)
    assert order[:K] == expected, "重放排名与原查询不一致，请核对候选上限和融合规则"
    print(f"  q10 纯图前五 {channels['ppr'][:K]}，融合前六 {order[: K + 1]}")


def experiment(label: str, embedder: Embedder, cost: TokenCost, *, link_other: bool | None) -> None:
    meter = Meter()
    if link_other is None:
        extractor = RuleExtractor()
    else:
        extractor = LLMExtractor(make_scripted_llm(meter, link_other=link_other))
    store = GraphMemory(extractor=extractor, embedder=embedder, meter=meter)
    store.add_many(as_memory_items(), user_id=USER)
    print(f"\n{label}  {store.stats(user_id=USER)}")
    usage(meter, f"写入 {len(MINI_MEMORIES)} 条", cost)
    print(f"  批量写入 {meter.summary(op='add')['latency_ms_mean']} ms")

    meter.reset()
    scores = {}
    rankings = {}
    for q in MINI_QUERIES:
        hits = store.search(q.text, user_id=USER, k=K)
        rankings[q.qid] = [h.item.metadata["rid"] for h in hits]
        scores[q.qid] = recall_at_k(rankings[q.qid], q.gold, K)
    usage(meter, f"查询 {len(MINI_QUERIES)} 题", cost)
    print(f"  检索均值 {meter.summary(op='search')['latency_ms_mean']} ms")
    multi = mean(scores[q.qid] for q in MINI_QUERIES if q.capability == "多跳")
    print(f"  Recall@{K} 总体 {mean(scores.values()):.1%}，多跳 {multi:.1%}")
    # 重放会额外调用查询抽取器，放在记录费用之后。
    trace_project(store, rankings["q10"])


def main() -> None:
    embedder = get_embedder(os.getenv("AGENT_MEM_EMBED_MODEL") or "fake")
    cost = TokenCost()
    print(f"第 4 章实验三 · 抽取与检索，编码器 {embedder.name}")
    print(f"假设每百万 token 输入 ${cost.price_in}、输出 ${cost.price_out}。模拟无实际费用。")
    experiment("规则", embedder, cost, link_other=None)
    experiment("预设三元组", embedder, cost, link_other=True)
    experiment("预设三元组，仅去掉 m08 的项目关系后重建", embedder, cost, link_other=False)
    print("""
读法
  找 m07 在纯图、融合中的名次。对比后两组时，m08 原文和向量都保留。
  写入时三元组为空且规则也没得到三元组，会再抽一次实体。查询也要抽种子。
  两段分别按输入和输出估价，不含额外的 q10 排名重放、向量编码或生成答案。
  耗时含本机初始化，计数随分词器变化。预设三元组和 fake 向量只供检验流程。
""")


if __name__ == "__main__":
    main()
