# offline-ok
"""题目 11：从成功轨迹归纳技能，并按阈值触发反思。"""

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
        """TODO 未使用的技能成功率应为 0。"""
        raise NotImplementedError


class SkillBook:
    def __init__(self, reflect_threshold: int = 3) -> None:
        self.skills: list[Skill] = []
        self.events: list[str] = []
        self._importance = 0
        self.reflect_threshold = reflect_threshold

    def add_event(self, text: str, *, importance: int = 1) -> None:
        """TODO 记录事件并累积反思分。"""
        raise NotImplementedError

    def reflect(self) -> str | None:
        """TODO 达到阈值后生成摘要并清零计数。"""
        raise NotImplementedError

    def distill(self, name: str, trigger: str, steps: list[str]) -> Skill:
        """TODO 从一条成功轨迹建立技能，并复制 steps 列表。"""
        raise NotImplementedError

    def record_use(self, skill: Skill, *, success: bool) -> None:
        """TODO 记录使用次数和成功次数。"""
        raise NotImplementedError

    def find(self, task: str) -> Skill | None:
        """TODO 按 trigger 而不是 steps 做简单词重叠匹配。"""
        raise NotImplementedError
