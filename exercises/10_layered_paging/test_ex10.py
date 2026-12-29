from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

_spec = spec_from_file_location("solution_ex10", Path(__file__).with_name("solution.py"))
assert _spec and _spec.loader
_mod = module_from_spec(_spec)
_spec.loader.exec_module(_mod)
LayeredStore = _mod.LayeredStore


def test_core_budget_forces_paging():
    store = LayeredStore(core_budget=3, recall_capacity=2)
    store.add("常驻 甲", importance=10)
    store.add("冷门 乙", importance=1)
    store.add("新内容 丙", importance=2)
    assert sum(len(entry.text.split()) for entry in store.entries if entry.layer == "core") <= 3


def test_archival_is_hidden_by_default():
    store = LayeredStore(core_budget=1, recall_capacity=0)
    cold = store.add("冷门 记忆", importance=1)
    store.add("新鲜 内容", importance=2)
    assert cold.layer == "archival"
    assert store.search("冷门") == []
    assert store.search("冷门", include_archival=True) == [cold]


def test_search_heat_can_protect_entry():
    store = LayeredStore(core_budget=2, recall_capacity=2)
    hot = store.add("热点", importance=5)
    store.search("热点")
    store.add("新条目", importance=1)
    assert hot.layer == "core"


def test_promote_archival_entry():
    store = LayeredStore(core_budget=2, recall_capacity=0)
    cold = store.add("冷门", importance=1)
    store.add("新鲜", importance=2)
    store.promote(cold)
    assert cold.layer == "core"


if __name__ == "__main__":
    test_core_budget_forces_paging()
    test_archival_is_hidden_by_default()
    test_search_heat_can_protect_entry()
    test_promote_archival_entry()
