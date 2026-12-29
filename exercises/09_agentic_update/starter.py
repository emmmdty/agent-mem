# offline-ok
"""运行：python exercises/09_agentic_update/test_ex09.py
问题：自己补全“Agentic memory：写入时先问“这是新增还是修正””中的接口。
预计耗时：约 25 分钟。
"""

from dataclasses import dataclass, field


@dataclass
class Record:
    text: str
    tags: set[str] = field(default_factory=set)
    kind: str = "note"
    active: bool = True
    source_ids: list[int] = field(default_factory=list)


@dataclass
class Decision:
    action: str
    target: int | None


class AgenticJournal:
    def __init__(self) -> None:
        self.records: list[Record] = []

    def ingest(self, text: str, tags: set[str]) -> Decision:
        """TODO 处理 ADD、UPDATE、NOOP，并返回决策。"""
        raise NotImplementedError

    def reflect(self) -> Record | None:
        """TODO 用当前 note 生成一条 reflection，且不要让它再次触发反思。"""
        raise NotImplementedError
