# offline-ok
"""题目 08 参考实现：双时间轴事实表。"""

from dataclasses import dataclass
from datetime import datetime


@dataclass
class Fact:
    predicate: str
    value: str
    recorded_at: datetime
    valid_from: datetime
    valid_to: datetime | None = None

    def is_valid_at(self, when: datetime) -> bool:
        return self.valid_from <= when and (self.valid_to is None or when < self.valid_to)


class Timeline:
    def __init__(self) -> None:
        self.facts: list[Fact] = []

    def add(
        self,
        predicate: str,
        value: str,
        *,
        recorded_at: datetime,
        valid_from: datetime | None = None,
    ) -> Fact:
        starts = valid_from or recorded_at
        fact = Fact(predicate, value, recorded_at, starts)
        for old in self.facts:
            if old.predicate != predicate or old.value == value:
                continue
            if old.valid_from < starts and (old.valid_to is None or old.valid_to > starts):
                old.valid_to = starts
            elif old.valid_from > starts and (
                fact.valid_to is None or fact.valid_to > old.valid_from
            ):
                fact.valid_to = old.valid_from
        self.facts.append(fact)
        return fact

    def current(self, predicate: str, *, as_of: datetime) -> Fact | None:
        candidates = [
            fact for fact in self.facts if fact.predicate == predicate and fact.is_valid_at(as_of)
        ]
        return max(candidates, key=lambda fact: fact.valid_from, default=None)

    def history(self, predicate: str) -> list[Fact]:
        return sorted(
            (fact for fact in self.facts if fact.predicate == predicate),
            key=lambda fact: fact.valid_from,
        )
