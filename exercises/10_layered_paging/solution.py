# offline-ok
"""运行：python exercises/10_layered_paging/test_ex10.py
问题：核对“分层记忆：把热点放进 core”的标准库参考实现。
预计耗时：约 25 分钟。
"""

from dataclasses import dataclass


@dataclass
class Entry:
    text: str
    importance: float
    layer: str = "core"
    hits: int = 0

    @property
    def heat(self) -> float:
        return self.importance + self.hits


def _tokens(text: str) -> int:
    return max(1, len(text.split()))


class LayeredStore:
    def __init__(self, core_budget: int, recall_capacity: int) -> None:
        if core_budget <= 0 or recall_capacity < 0:
            raise ValueError("预算必须为正，recall_capacity 不能为负")
        self.entries: list[Entry] = []
        self.core_budget = core_budget
        self.recall_capacity = recall_capacity

    def add(self, text: str, *, importance: float = 1.0) -> Entry:
        entry = Entry(text, importance)
        self.entries.append(entry)
        self._rebalance()
        return entry

    def _rebalance(self) -> None:
        core = [entry for entry in self.entries if entry.layer == "core"]
        used = sum(_tokens(entry.text) for entry in core)
        for entry in sorted(core, key=lambda item: (item.heat, self.entries.index(item))):
            if used <= self.core_budget:
                break
            entry.layer = "recall"
            used -= _tokens(entry.text)
        recall = [entry for entry in self.entries if entry.layer == "recall"]
        overflow = sorted(recall, key=lambda item: (item.heat, self.entries.index(item)))[
            : max(0, len(recall) - self.recall_capacity)
        ]
        for entry in overflow:
            entry.layer = "archival"

    def search(self, query: str, *, include_archival: bool = False) -> list[Entry]:
        words = set(query.casefold().split())
        allowed = {"core", "recall"} | ({"archival"} if include_archival else set())
        hits = [
            entry
            for entry in self.entries
            if entry.layer in allowed and words & set(entry.text.casefold().split())
        ]
        for entry in hits:
            entry.hits += 1
        return hits

    def promote(self, entry: Entry) -> None:
        if not any(candidate is entry for candidate in self.entries):
            raise ValueError("找不到这条记忆")
        entry.layer = "core"
        entry.hits += 1
        self._rebalance()
