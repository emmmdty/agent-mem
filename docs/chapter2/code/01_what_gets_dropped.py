# offline-ok
"""第 2 章实验一。只交换第 3、4 条消息，哪个窗口还看得见过敏记录？

    python docs/chapter2/code/01_what_gets_dropped.py

CPU 离线约 1 秒。把相同问题交给 MockLLM，分开记录历史和问题的用量。
"""

from __future__ import annotations

from minimem import MemoryItem
from minimem.utils.metering import Meter
from minimem.utils.mock_llm import MockLLM
from minimem.utils.tokens import count_tokens
from minimem.window import EvictionPolicy, WindowMemory

USER = "u1"
BUDGET = 260  # token，刻意调小以便在几十轮内看到效果

KEY = "我对花生过敏，以后帮我点餐一定要注意。"
CONVERSATION = [
    "你好，我叫小明。",
    "我在星辰银行工作，是一名信贷风控工程师。",
    KEY,
    *[f"今天第 {i} 件事：例行的项目沟通与文档整理，没有特别的进展。" for i in range(1, 38)],
]

PROBE = "我对什么过敏？"


def build(policy: EvictionPolicy, lines: list[str], budget: int = BUDGET) -> WindowMemory:
    store = WindowMemory(budget_tokens=budget, policy=policy, n_sink=3, meter=Meter())
    for text in lines:
        item = MemoryItem(text, metadata={"pinned": policy == "pinned" and "过敏" in text})
        store.add(item, user_id=USER)
    return store


def report(label: str, history: list[str]) -> None:
    messages = [{"role": "user", "content": text} for text in history]
    messages.append({"role": "user", "content": PROBE})
    response = MockLLM(context_limit=100_000).chat(messages)
    tokens = sum(count_tokens(t) for t in history)
    visible = "在" if KEY in history else "不在"
    print(
        f"  {label}  {len(history)} 条  历史 {tokens}  加问题 {response.tokens_in}  "
        f"原句{visible}窗口内  {response.content}"
    )


def main() -> None:
    print(f"第 2 章实验一 · {len(CONVERSATION)} 条历史，预算 {BUDGET} token")
    print(f"另加问题「{PROBE}」，占 {count_tokens(PROBE)} token")
    moved = CONVERSATION.copy()
    moved[2], moved[3] = moved[3], moved[2]
    for position, lines in [(3, CONVERSATION), (4, moved)]:
        print(f"\n过敏记录在第 {position} 条")
        report("全历史", lines)
        for policy in ("recent", "sink", "pinned"):
            store = build(policy, lines)
            report(policy, [item.content for item in store.visible(user_id=USER)])

    recent = build("recent", CONVERSATION)
    dropped = recent.evicted(user_id=USER)
    print(f"\n原顺序下 recent 窗外 {len(dropped)} 条，库里仍有 {len(recent.all(user_id=USER))} 条")
    for item in dropped[:3]:
        print(f"  {item.content}")
    messages = [{"role": "user", "content": text} for text in [*CONVERSATION, PROBE]]
    limited = MockLLM(context_limit=BUDGET).chat(messages)
    print(f"\n把全历史交给上限为 {BUDGET} 的 MockLLM，问题也占空间")
    print(
        f"  截掉 {limited.debug['被截断的消息数']} 条，剩 {limited.tokens_in} token。{limited.content}"
    )
    print("""
读法
  先比较同一行的历史和加问题两列。预算只限制历史，全历史组不裁剪。
  再看交换前后的 sink 和 pinned。开头三条按位置选，钉住标记跟着过敏原句走。
  即使有标记，剩余预算也要装得下整条消息。移出窗口后，默认仍能从 all 查到。
  MockLLM 用规则识别问题和原句。这里只检查给了它什么证据，未测试真实模型。
""")


if __name__ == "__main__":
    main()
