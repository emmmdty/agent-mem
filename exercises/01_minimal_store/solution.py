# offline-ok
"""运行：python exercises/01_minimal_store/test_ex01.py
问题：核对“最小记忆库：先把边界写对”的标准库参考实现。
预计耗时：约 15 分钟。
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Memory:
    content: str
    user_id: str
    metadata: dict[str, str] = field(default_factory=dict)


class MemoryStore:
    def __init__(self) -> None:
        self._items: list[Memory] = []

    def add(self, content: str, *, user_id: str, metadata: dict[str, str] | None = None) -> Memory:
        if not user_id.strip():
            raise ValueError("user_id 不能为空")
        item = Memory(content, user_id, dict(metadata or {}))
        self._items.append(item)
        return item

    def search(self, query: str, *, user_id: str, k: int = 3) -> list[Memory]:
        if not user_id.strip():
            raise ValueError("user_id 不能为空")
        if k < 0:
            raise ValueError("k 不能为负")
        terms = query.lower().split()
        scored = []
        for order, item in enumerate(self._items):
            if item.user_id != user_id:
                continue
            score = sum(term in item.content.lower() for term in terms)
            if score:
                scored.append((score, -order, item))
        scored.sort(reverse=True)
        return [item for _, _, item in scored[:k]]

    def delete(self, memory: Memory, *, user_id: str) -> None:
        if memory.user_id != user_id:
            raise PermissionError("不能删除其他用户的记忆")
        for index, item in enumerate(self._items):
            if item is memory:
                del self._items[index]
                return
        raise ValueError("找不到这条记忆")
