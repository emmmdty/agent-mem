# offline-ok
"""第 8 章实验二：反思与技能库。

    AGENT_MEM_EMBED_MODEL=fake python docs/chapter8/code/02_reflection_and_skills.py

离线约 1 秒。把反思窗口从 12 条扩大到 14 条，哪条结论才有了足够的证据？

两个机制：

  **反思**：累积重要性越过阈值时，让 LLM 从近期记忆归纳出更高层的洞察。
  **技能库**：把成功的执行轨迹归纳成带触发条件和参数槽的可复用流程。

本脚本用 ScriptedLLM 模拟打分、反思和技能归纳（离线可跑）。**它模拟的是格式和用量，
不是 LLM 的判断力**——真实模型归纳出的洞察质量差别很大，而这一章的
结论恰恰依赖那个判断力。正文会明确指出哪些结论换真模型会变。
"""

from __future__ import annotations

import json
import warnings

from minimem.eval import as_memory_items
from minimem.skill import SkillMemory
from minimem.utils.embedding import get_embedder
from minimem.utils.llm import ScriptedLLM
from minimem.utils.metering import Meter

USER = "u_bench"


def make_llm(meter: Meter) -> ScriptedLLM:
    """注册三种调用的预设逻辑。"""
    llm = ScriptedLLM(meter=meter, store_label="skill")

    # importance：按关键词给分，模拟一个「和规则版差不多」的模型
    def importance(prompt: str) -> str:
        # 评分说明里也有「过敏史」，只在待评分的记忆里匹配。
        _, marker, text = prompt.partition("\n记忆：")
        if not marker:
            raise ValueError("找不到打分输入，请检查 IMPORTANCE_PROMPT")
        high = ("过敏", "离职", "入职", "搬家", "我叫")
        mid = ("喜欢", "尽量", "麻烦", "习惯", "负责")
        score = 9 if any(w in text for w in high) else 5 if any(w in text for w in mid) else 2
        return json.dumps({"score": score, "reason": "模拟打分"}, ensure_ascii=False)

    # 只演示一条归纳规则。三条偏好缺任意一条，就不生成这条综合结论。
    def reflect(prompt: str) -> str:
        records = prompt.partition("\n记忆：\n")[2].splitlines()
        required = ("开会尽量安排在下午", "文档麻烦发 Markdown", "邮件我基本不看，有事直接发消息")
        insights = []
        if all(any(phrase in line for line in records) for phrase in required):
            insights.append("沟通偏好：会议排下午、用消息而非邮件、文档要 Markdown")
        return json.dumps({"insights": insights}, ensure_ascii=False)

    # 技能归纳
    def distill(prompt: str) -> str:
        return json.dumps(
            {
                "name": "排查慢 SQL",
                "trigger": "同事反馈某个查询很慢，需要定位原因",
                "steps": [
                    "拿到 {查询语句} 与执行环境",
                    "看执行计划，确认是否走了索引",
                    "检查 join 条件是否写错或缺失",
                    "对 {关键字段} 补索引后复测",
                    "把结论同步到 {文档位置}",
                ],
                "params": ["查询语句", "关键字段", "文档位置"],
            },
            ensure_ascii=False,
        )

    llm.register("重要性分数", importance)
    llm.register("归纳出 1~3 条更高层的洞察", reflect)
    llm.register("归纳成一个可复用的流程", distill)
    return llm


def part1_reflection(embedder) -> None:
    print("\n  第一部分：反思")
    print("  " + "-" * 66)

    for window in (12, 14):
        meter = Meter()
        store = SkillMemory(
            llm=make_llm(meter),
            embedder=embedder,
            reflect_threshold=40,
            max_reflect_window=window,
            meter=meter,
        )
        store.add_many(as_memory_items(), user_id=USER)
        items = store.all(user_id=USER)
        before = meter.summary()
        print(f"\n    窗口 {window} 条，写入 {len(items)} 条后：{store.stats(user_id=USER)}")
        print(f"    累积重要性已达阈值？{store.should_reflect(user_id=USER)}")
        for item in items:
            if item.metadata["rid"] in ("m11", "m27"):
                print(f"    打分 {item.metadata['importance']}：{item.content}")

        # 本例只写入普通消息，窗口按写入顺序取末尾若干条。
        recent = items[-window:]
        print("    窗口内的偏好证据：")
        for item in recent:
            if item.metadata["rid"] in ("m17", "m18", "m19"):
                print(f"      {item.metadata['rid']} {item.content}")

        insights = store.maybe_reflect(user_id=USER)
        after = meter.summary()
        print(f"    反思产出 {len(insights)} 条洞察")
        for item in insights:
            print(f"      · {item.content}")
        print(
            f"    模拟打分 {before['llm_calls']} 次，{before['tokens_total']} token。"
            f"反思 {after['llm_calls'] - before['llm_calls']} 次，"
            f"{after['tokens_total'] - before['tokens_total']} token。"
        )
        print(f"    调用后累积重要性：{store.stats(user_id=USER)['累积重要性']}")


def part2_skills(embedder) -> None:
    print("\n  第二部分：技能库")
    print("  " + "-" * 66)

    meter = Meter()
    store = SkillMemory(llm=make_llm(meter), embedder=embedder, meter=meter)

    trace = [
        "同事说订单查询接口很慢",
        "拉了那条 SQL，看执行计划",
        "发现 join 条件漏了一个字段，走了全表扫描",
        "补上索引后从 3.2s 降到 40ms",
        "把结论写进了团队文档",
    ]
    print("\n    第一次遇到这类问题，走了 5 步：")
    for i, step in enumerate(trace, 1):
        print(f"      {i}. {step}")

    before = meter.summary()["tokens_total"]
    skill = store.distill_skill(trace, user_id=USER)
    distill_cost = meter.summary()["tokens_total"] - before

    if skill is None:
        print("\n    ⚠️  归纳失败（LLM 返回的格式不对）")
        return

    print(f"\n    归纳出的可复用流程（花了 {distill_cost} token）：")
    for line in skill.render().splitlines():
        print(f"      {line}")

    print("\n    ── 第二次遇到类似问题 ──")
    task = "线上有个查询特别慢，帮我看看什么原因"
    found = store.find_skill(task, user_id=USER)
    print(f"    任务：「{task}」")
    if found:
        print(
            f"    命中技能：{found.name}（成功率 {found.success_rate:.0%}，用过 {found.uses} 次）"
        )
        print("    → 不必从头摸索，直接照着 5 步走")
        store.record_use(found.sid, user_id=USER, success=True)
        print(f"    执行后回填：用过 {found.uses} 次，成功率 {found.success_rate:.0%}")
    else:
        print("    没有命中任何技能")

    print(
        """
    三个设计细节值得注意：

    · **匹配的是 trigger，不是 steps。** 用户描述的是「问题」，
      而 trigger 描述的正是「什么问题适用」。拿 steps 去匹配问题，
      是技能库检索最常见的设计错误。

    · **没用过的技能成功率是 0%，不是 100%。** 把「没试过」当成
      「一定成功」，会让刚归纳出来、从未验证的流程被优先推荐。

    · **失败也要记。** Reflexion 的核心正是把失败的教训写进记忆、下次避开。
      只记成功的技能库，会一直重复同一个错误。
"""
    )


def part3_caveat() -> None:
    print(
        """
  读法：

    · 两轮独立写入同一批消息，打分只看消息内容。检查过敏记录和午餐闲聊是否同分。
    · 达到阈值只决定是否尝试反思。12 条窗口缺会议与文档偏好，14 条才集齐三条。
      这里用预设规则检查证据，无法证明真实模型会正确归纳。
    · 分开看每轮打分与反思的模拟用量。即使没有产出洞察，反思调用也消耗 token。
    · 技能匹配只说明找到了模板。没有连接数据库，也没有测量 SQL 性能。
"""
    )


def main() -> None:
    print("\n第 8 章实验二：反思与技能库")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        embedder = get_embedder()
    part1_reflection(embedder)
    part2_skills(embedder)
    part3_caveat()


if __name__ == "__main__":
    main()
