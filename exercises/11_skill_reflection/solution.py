# offline-ok
"""运行：python exercises/11_skill_reflection/test_ex11.py
问题：核对“技能记忆：什么时候值得反思”的标准库参考实现。
预计耗时：约 25 分钟。
"""

from dataclasses import dataclass


@dataclass
class Skill:
    name: str
    trigger: str
    steps: list[str]
    uses: int = 0
    successes: int = 0

    @property
    def success_rate(self) -> float:
        return self.successes / self.uses if self.uses else 0.0


class SkillBook:
    def __init__(self, reflect_threshold: int = 3) -> None:
        if reflect_threshold <= 0:
            raise ValueError("reflect_threshold 必须为正")
        self.skills: list[Skill] = []
        self.events: list[str] = []
        self._importance = 0
        self.reflect_threshold = reflect_threshold

    def add_event(self, text: str, *, importance: int = 1) -> None:
        self.events.append(text)
        self._importance += max(0, importance)

    def reflect(self) -> str | None:
        if self._importance < self.reflect_threshold or not self.events:
            return None
        result = "近期反思：" + "；".join(self.events[-3:])
        self._importance = 0
        return result

    def distill(self, name: str, trigger: str, steps: list[str]) -> Skill:
        skill = Skill(name, trigger, list(steps))
        self.skills.append(skill)
        return skill

    def record_use(self, skill: Skill, *, success: bool) -> None:
        if not any(candidate is skill for candidate in self.skills):
            raise ValueError("技能不在技能库中")
        skill.uses += 1
        skill.successes += int(success)

    def find(self, task: str) -> Skill | None:
        query = set(task.casefold().split())
        candidates = []
        for skill in self.skills:
            trigger = set(skill.trigger.casefold().split())
            overlap = len(query & trigger)
            if overlap:
                candidates.append((overlap, skill))
        return max(candidates, key=lambda item: item[0])[1] if candidates else None
