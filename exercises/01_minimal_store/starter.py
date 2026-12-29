# offline-ok
"""运行：python exercises/01_minimal_store/test_ex01.py
问题：自己补全“最小记忆库：先把边界写对”中的接口。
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
        """写入并返回记忆。空 user_id 应抛 ValueError。"""
        # TODO: 校验 user_id，创建 Memory 并保存。
        # TODO: 过滤用户后按关键词命中数排序。
        # TODO: 拒绝越权删除并移除这条记忆。
        raise NotImplementedError

    def search(self, query: str, *, user_id: str, k: int = 3) -> list[Memory]:
        """只在该用户的记忆中按关键词命中数排序。"""
        raise NotImplementedError

    def delete(self, memory: Memory, *, user_id: str) -> None:
        """只允许所属用户删除。"""
        raise NotImplementedError
