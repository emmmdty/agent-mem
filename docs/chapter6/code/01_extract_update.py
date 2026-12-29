# offline-ok
"""第 6 章实验一。搬家后，检索到的笔记与送入上下文的住址一致吗？

    AGENT_MEM_EMBED_MODEL=fake python docs/chapter6/code/01_extract_update.py

预计几秒。ScriptedLLM 按预设规则选择动作，不能用来评估真实模型的判断力。
"""

from __future__ import annotations

import json
import os

from minimem.agentic import AgenticMemory, format_decisions
from minimem.base import MemoryItem
from minimem.utils.embedding import Embedder, get_embedder
from minimem.utils.llm import ScriptedLLM
from minimem.utils.metering import Meter

USER = "u_demo"

# 一段带冲突的时间线：换工作 + 搬家 + 一次重复陈述
TIMELINE = [
    "我在星辰银行工作，是一名信贷风控工程师。",
    "我住在城西的枫林小区。",
    "我对花生过敏，点餐要特别注意。",
    "对了，我是在星辰银行做风控的。",  # 重复，应 NOOP
    "我下周就要从星辰银行离职了。",  # 修正雇主，应 UPDATE
    "上周搬家了，现在住城东的沿江花园。",  # 修正住址，应 UPDATE
]


def make_llm(meter: Meter) -> ScriptedLLM:
    llm = ScriptedLLM(meter=meter, store_label="agentic")

    def note(prompt: str) -> str:
        text = prompt.split("消息：", 1)[-1].strip()
        table = {
            "离职": (["离职", "星辰银行"], ["工作"]),
            "星辰银行": (["工作", "星辰银行", "风控"], ["工作", "身份"]),
            "枫林小区": (["住址", "枫林小区"], ["生活"]),
            "花生": (["过敏", "花生"], ["健康"]),
            "沿江花园": (["搬家", "沿江花园"], ["生活"]),
        }
        keywords, tags = ["记忆"], ["临时"]
        for key, (kw, tg) in table.items():
            if key in text:
                keywords, tags = kw, tg
                break
        return json.dumps(
            {"summary": text.rstrip("。"), "keywords": keywords, "tags": tags},
            ensure_ascii=False,
        )

    def decide(prompt: str) -> str:
        new = prompt.split("新信息：", 1)[-1].split("\n", 1)[0]
        existing = prompt.split("已有记忆：", 1)[-1]

        def index_of(keyword: str) -> int | None:
            for line in existing.splitlines():
                if line.startswith("[") and keyword in line:
                    return int(line[1 : line.index("]")])
            return None

        if "是在星辰银行做风控" in new:
            return json.dumps(
                {"action": "NOOP", "target": None, "reason": "与已有记忆重复"}, ensure_ascii=False
            )
        if "离职" in new:
            i = index_of("星辰银行")
            if i is not None:
                return json.dumps(
                    {"action": "UPDATE", "target": i, "reason": "雇主状态变更"}, ensure_ascii=False
                )
        if "沿江花园" in new:
            i = index_of("枫林小区")
            if i is not None:
                return json.dumps(
                    {"action": "UPDATE", "target": i, "reason": "住址已搬迁"}, ensure_ascii=False
                )
        return json.dumps({"action": "ADD", "target": None, "reason": "新信息"}, ensure_ascii=False)

    llm.register("加工成一条结构化记忆笔记", note)
    llm.register("判断新信息与已有记忆的关系", decide)
    return llm


def demonstrate(embedder: Embedder, threshold: float) -> None:
    meter = Meter()
    store = AgenticMemory(
        llm=make_llm(meter), embedder=embedder, meter=meter, link_threshold=threshold
    )
    print(
        f"\n  编码器 {embedder.name}，候选阈值 {threshold:.2f}，依次写入 {len(TIMELINE)} 条消息：\n"
    )
    returned = [store.add(MemoryItem(text), user_id=USER) for text in TIMELINE]

    print(format_decisions(store.decisions))

    print("\n  写入后库里实际存了几条：")
    for item in store.all(user_id=USER):
        note = store.note_of(item.id)
        updated = item.metadata.get("updated", 0)
        mark = f"（被更新过 {updated} 次）" if updated else ""
        print(f"    · {note.summary if note else item.content}{mark}")
        if note and note.tags:
            print(f"        标签 {note.tags}　链接 {len(note.links)} 条")

    stats = store.stats(user_id=USER)
    print(f"\n  {stats}")
    print(f"  共保留 {stats['记忆数']} 条，决策调用 {stats['LLM 调用'] - len(TIMELINE)} 次。")

    stored = {item.id for item in store.all(user_id=USER)}
    print(f"  第四次返回的 ID 在库里吗？{returned[3] in stored}")
    print(f"  搬家消息和原住址是否返回同一 ID？{returned[5] == returned[1]}")
    query = "沿江花园"
    hit = store.search(query, user_id=USER, k=1)[0]
    print(f"  查「{query}」，第一名的摘要：{hit.debug['summary']}")
    print(f"  同一条的原文：{hit.content}")
    print(f"  as_context 实际拼入：{store.as_context(query, user_id=USER, k=1)}")


def main() -> None:
    print("\n第 6 章实验一：先找候选，再决定是否更新")
    embedder = get_embedder(os.getenv("AGENT_MEM_EMBED_MODEL") or "fake")
    demonstrate(embedder, 0.40)
    print("\n  对照：放开相似度门槛，仍只取前三条，用同样的模拟规则判断。")
    demonstrate(embedder, -1.0)
    print(
        """
  读法：先看决策调用次数。没有候选时直接新增，注册的重复判断不会执行。
  再对照第四次写入返回的 ID 和记录表。NOOP 也会返回 ID，但不会保存新记录。
  搬家触发 UPDATE 时，旧 ID 的笔记和向量变了，原文还在。as_context 拼的是原文。
  这段模拟没有验证离职日期，也不能证明降低门槛会让更新更准确。
"""
    )


if __name__ == "__main__":
    main()
