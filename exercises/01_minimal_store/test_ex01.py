# offline-ok
"""运行：python exercises/01_minimal_store/test_ex01.py
问题：验证最小记忆库的用户隔离、检索和删除。
预计耗时：少于 1 秒。
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from importlib.util import module_from_spec, spec_from_file_location

_spec = spec_from_file_location("solution_ex01", Path(__file__).with_name("solution.py"))
assert _spec and _spec.loader
_solution = module_from_spec(_spec)
sys.modules[_spec.name] = _solution
_spec.loader.exec_module(_solution)
Memory = _solution.Memory
MemoryStore = _solution.MemoryStore


def test_crud_and_isolation() -> None:
    store = MemoryStore()
    a = store.add("我喜欢 Python 和蓝色", user_id="alice")
    store.add("我喜欢 Java", user_id="bob")
    assert [x.content for x in store.search("Python", user_id="alice")] == [a.content]
    assert store.search("Java", user_id="alice") == []
    store.delete(a, user_id="alice")
    assert store.search("Python", user_id="alice") == []


def test_validation() -> None:
    store = MemoryStore()
    try:
        store.add("x", user_id=" ")
    except ValueError:
        pass
    else:
        raise AssertionError("空 user_id 应被拒绝")


def test_delete_rejects_equal_memory_from_outside_store() -> None:
    store = MemoryStore()
    stored = store.add("同值内容", user_id="alice")
    outsider = Memory(stored.content, stored.user_id, dict(stored.metadata))
    try:
        store.delete(outsider, user_id="alice")
    except ValueError:
        pass
    else:
        raise AssertionError("不能删除不属于该存储的同值对象")
    assert store.search("同值内容", user_id="alice") == [stored]


def test_search_rejects_negative_k() -> None:
    try:
        MemoryStore().search("内容", user_id="alice", k=-1)
    except ValueError:
        pass
    else:
        raise AssertionError("k 不能为负")


if __name__ == "__main__":
    test_crud_and_isolation()
    test_validation()
    test_delete_rejects_equal_memory_from_outside_store()
    test_search_rejects_negative_k()
