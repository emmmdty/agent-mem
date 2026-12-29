# offline-ok
"""题目 10：把记忆放进 core、recall、archival 三层。"""

from dataclasses import dataclass


@dataclass
class Entry:
    text: str
    importance: float
    layer: str = "core"
    hits: int = 0


class LayeredStore:
    def __init__(self, core_budget: int, recall_capacity: int) -> None:
        self.entries: list[Entry] = []
        self.core_budget = core_budget
        self.recall_capacity = recall_capacity

    def add(self, text: str, *, importance: float = 1.0) -> Entry:
        """TODO 写入 core 并换页。"""
        raise NotImplementedError

    def search(self, query: str, *, include_archival: bool = False) -> list[Entry]:
        """TODO 搜索可见层，并给命中的条目增加 hits。"""
        raise NotImplementedError

    def promote(self, entry: Entry) -> None:
        """TODO 把冷记忆捞回 core，再重新换页。"""
        raise NotImplementedError
