# offline-ok
"""第 9 章实验二。只改首都这一格，哪些题会答错？

    python docs/chapter9/code/02_why_editing_is_hard.py

纯标准库，预计不到一秒。用字典练习设计检查题，未加载模型。
约定虚构情境中法国同一时刻只有一个首都，候选城市仅限下列三座。
"""

from __future__ import annotations

from dataclasses import dataclass, field

CITIES = ("巴黎", "里昂", "马赛")
IS_CAPITAL = "是法国首都吗"
UNKNOWN = "（不知道）"


@dataclass
class ToyModel:
    """正向答案和反向判断各存一份，方便观察漏更新。"""

    facts: dict[tuple[str, str], str]
    aliases: dict[str, str] = field(default_factory=lambda: {"首府": "首都"})

    def ask(self, subject: str, relation: str) -> str:
        return self.facts.get((subject, self.aliases.get(relation, relation)), UNKNOWN)

    def edit(self, city: str, *, sync: bool = False) -> None:
        if city not in CITIES:
            raise ValueError(f"候选城市中没有{city}")
        self.facts["法国", "首都"] = city
        if sync:
            # 重算全部判断，连前几次漏掉的旧答案也能纠正。
            for candidate in CITIES:
                self.facts[candidate, IS_CAPITAL] = "是" if candidate == city else "否"


def build() -> ToyModel:
    facts = {(city, "位于"): "法国" for city in CITIES}
    facts["德国", "首都"] = "柏林"
    model = ToyModel(facts)
    model.edit("巴黎", sync=True)
    return model


def probe(model: ToyModel) -> tuple[str, ...]:
    return (
        model.ask("法国", "首都"),
        model.ask("法国", "首府"),
        model.ask("巴黎", IS_CAPITAL),
        model.ask("里昂", IS_CAPITAL),
        model.ask("巴黎", "位于"),
        model.ask("德国", "首都"),
    )


def demo_ripple() -> None:
    model = build()
    before = probe(model)
    model.edit("里昂")
    stale = probe(model)
    model.edit("里昂", sync=True)
    fixed = probe(model)

    assert before == ("巴黎", "巴黎", "是", "否", "法国", "柏林")
    assert stale == ("里昂", "里昂", "是", "否", "法国", "柏林")
    assert fixed == ("里昂", "里昂", "否", "是", "法国", "柏林")
    questions = (
        "法国的首都？",
        "法国的首府？",
        "巴黎是法国首都吗？",
        "里昂是法国首都吗？",
        "巴黎位于哪个国家？",
        "德国的首都？",
    )
    print("问题 | 编辑前 | 只改首都 | 同步反向判断")
    for row in zip(questions, before, stale, fixed, strict=True):
        print(" | ".join(row))

    model.aliases.clear()
    assert probe(model) == ("里昂", UNKNOWN, "否", "是", "法国", "柏林")
    print(f"清空别名后，法国的首府？{model.ask('法国', '首府')}")


def demo_multi_edit() -> None:
    model = build()
    for city in ("里昂", "马赛"):
        model.edit(city, sync=True)
        assert model.ask("法国", "首都") == city
        assert [c for c in CITIES if model.ask(c, IS_CAPITAL) == "是"] == [city]
    print("依次同步到里昂、马赛，当前只有马赛被标为首都。")

    # 故意把上一版的一个判断放回来，模拟旧缓存仍在生效。
    model.facts["里昂", IS_CAPITAL] = "是"
    capitals = [c for c in CITIES if model.ask(c, IS_CAPITAL) == "是"]
    assert capitals == ["里昂", "马赛"]
    print("恢复一条旧判断，同一时刻被标为首都的城市有" + "、".join(capitals) + "。")


def main() -> None:
    print("第 9 章 · 虚构迁都练习（字典演示，无模型）")
    demo_ripple()
    demo_multi_edit()
    print("\n读法：对照后两列，找出应该翻转的两行。")
    print("首府靠别名命中，地理位置应保持不变。这里测的是表格规则，无法估计模型出错率。")


if __name__ == "__main__":
    main()
