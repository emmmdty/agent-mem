# offline-ok
"""运行：python exercises/08_temporal_facts/test_ex08.py
问题：自己补全“双时间轴：一句话什么时候才算生效”中的接口。
预计耗时：约 25 分钟。
"""

from dataclasses import dataclass
from datetime import datetime


@dataclass
class Fact:
    predicate: str
    value: str
    recorded_at: datetime
    valid_from: datetime
    valid_to: datetime | None = None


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
        """TODO 写入事实，并让同一属性的旧值在新值生效时失效。"""
        raise NotImplementedError

    def current(self, predicate: str, *, as_of: datetime) -> Fact | None:
        """TODO 返回该时点有效且最近生效的事实。"""
        raise NotImplementedError

    def history(self, predicate: str) -> list[Fact]:
        """TODO 按 valid_from 排序返回该属性的全部历史事实。"""
        raise NotImplementedError
