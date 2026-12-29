# offline-ok
"""第 1 章实验三：BufferMemory 的三堵墙。

    python docs/chapter1/code/03_buffer_walls.py

BufferMemory 已经能用了——实验一里它答对了「我对什么过敏」。
但它会在三个地方撞墙，而这三堵墙恰好对应本书后面九章要解决的问题：

    墙一  语义鸿沟   换个说法就检索不到          → 第 3 章（向量检索）
    墙二  规模天花板  全表扫描，条数一多就慢       → 第 3 章（索引）/ 第 7 章（分层）
    墙三  知识演化   入职计划和当前工作难区分    → 第 5、6 章（时序 / 更新）

离线 CPU 预计几秒。观察换问法、增加记录、改变新近性权重时，检索结果怎样变化。
"""

from __future__ import annotations

import random
import time

from minimem import BufferMemory
from minimem.utils.metering import Meter

USER = "u1"


def rule(title: str) -> None:
    print(f"\n{'=' * 70}\n  {title}\n{'=' * 70}")


# ----------------------------------------------------------------------
# 墙一：语义鸿沟
# ----------------------------------------------------------------------


def wall_1_semantic_gap() -> None:
    rule("墙一：语义鸿沟——同一件事，换个说法就找不到了")

    store = BufferMemory(recency_weight=0.0, meter=Meter())
    store.add_many(
        [
            "我从事信贷风险评估工作，主要看制造业客户。",
            "上周去了趟青海湖，风景不错。",
            "我们家的猫叫毛毛，今年三岁。",
            "最近在读《证券分析》。",
        ],
        user_id=USER,
    )

    queries = [
        ("我做什么工作？", "我从事信贷风险评估工作，主要看制造业客户。"),
        ("他的职业是什么？", "我从事信贷风险评估工作，主要看制造业客户。"),
        ("我养宠物了吗？", "我们家的猫叫毛毛，今年三岁。"),
        ("我最近旅游去哪了？", "上周去了趟青海湖，风景不错。"),
    ]

    print(f"  {'查询':<20}{'命中':<36}{'是否正确'}")
    print("  " + "-" * 66)
    hits_correct = 0
    for query, expected in queries:
        hits = store.search(query, user_id=USER, k=1)
        top = hits[0].content if hits else "（无结果）"
        ok = top == expected
        hits_correct += ok
        print(f"  {query:<20}{top[:34]:<36}{'✅' if ok else '❌'}")

    print(f"\n  正确 {hits_correct}/{len(queries)}")
    print(
        """
  第一问和目标共享「我、工、作」三个字。换成「他的职业是什么？」，
  工作记录只重合「制造业」的「业」，猫的记录重合「的」，后者的并集更小。
  去掉「他的」再查，工作记录回到第一。改问「他干啥？」，没有正分候选。
"""
    )


# ----------------------------------------------------------------------
# 墙二：规模天花板
# ----------------------------------------------------------------------


def wall_2_scale() -> None:
    rule("墙二：规模天花板——全表扫描的代价")

    random.seed(42)
    topics = ["项目进展", "客户拜访", "风控模型", "周末计划", "读书笔记", "系统告警"]
    sizes = [100, 1_000, 5_000, 20_000]

    print(f"  {'记忆条数':<12}{'单次检索均值(ms)':<20}{'相对 100 条':<14}{'每天 1 万次查询的耗时'}")
    print("  " + "-" * 74)

    baseline = None
    for n in sizes:
        meter = Meter()
        store = BufferMemory(meter=meter)
        store.add_many(
            [f"{random.choice(topics)}：第 {i} 条记录，涉及若干细节。" for i in range(n)],
            user_id=USER,
        )

        meter.reset()  # 只统计检索，不含写入
        for _ in range(20):
            store.search("风控模型的进展如何", user_id=USER, k=5)

        avg = meter.summary(op="search")["latency_ms_mean"]
        baseline = baseline or avg
        daily_hours = avg * 10_000 / 1000 / 3600
        ratio = f"{avg / baseline:.1f}×"
        print(f"  {n:<12,}{avg:<20.2f}{ratio:<14}{daily_hours:>14.2f} 小时")

    print(
        """
  每档用同一问句查 20 次，只统计检索。每次都要读完整个用户的记录，
  还要给正分候选排序。最后一列按单次均值乘一万估算累计耗时。
  这四档不能证明严格线性，也不能据此估计别的机器能承受多少并发。
"""
    )


# ----------------------------------------------------------------------
# 墙三：知识演化
# ----------------------------------------------------------------------


def wall_3_knowledge_evolution() -> None:
    rule("墙三：知识演化——旧事实不会自己消失")

    timeline = [
        "我在星辰银行工作。",
        "今天开了一天的会。",
        "我下周就要从星辰银行离职了。",
        "新工作定了，我下个月入职长风科技。",
        "周末去看了场电影。",
    ]
    print("  用户按时间顺序说过：")
    for i, line in enumerate(timeline, 1):
        print(f"    {i}. {line}")

    query = "我在哪工作？"
    for weight in (0.2, 0.0):
        store = BufferMemory(recency_weight=weight, meter=Meter())
        store.add_many(timeline, user_id=USER)
        top = store.search(query, user_id=USER, k=3)
        candidates = store.search(query, user_id=USER, k=len(timeline))
        print(f"\n  {query} 新近性权重 {weight}，最多取 5 条，实际返回 {len(candidates)} 条")
        for rank, hit in enumerate(candidates, 1):
            marker = "入选" if hit.item.id in {h.item.id for h in top} else "落选"
            print(
                f"    {rank}. {marker}  重合 {hit.debug['overlap']:.3f}  "
                f"新近性 {hit.debug['recency']:.2f}  合计 {hit.score:.3f}  {hit.content}"
            )

    print("""
  「入选」指真正进入前三。电影那条与问句没有重合，靠最后写入拿到新近性加分。
  权重调到零，电影和开会两条都不再返回。离职通知回到前三，仍然没说实际离职日。
""")


def main() -> None:
    print("\n第 1 章实验三：BufferMemory 的三堵墙")
    t0 = time.perf_counter()

    wall_1_semantic_gap()
    wall_2_scale()
    wall_3_knowledge_evolution()

    rule("读法")
    print(f"""  先看换问法后第一条命中了谁，再看条数增加时每次检索要多久。
  最后对比同一问题的两次排名。k 限制返回条数，不能保证证据够用。
  入职计划和当前工作可以同时成立。要回答今天在哪工作，还缺时间与履约证据。
  这次只测了检索，没调用模型生成答案。用时 {time.perf_counter() - t0:.1f} 秒。
""")


if __name__ == "__main__":
    main()
