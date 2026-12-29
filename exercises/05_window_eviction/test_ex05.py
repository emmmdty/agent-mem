# offline-ok
"""运行：python exercises/05_window_eviction/test_ex05.py
问题：验证 recent、sink 和 pinned 窗口策略。
预计耗时：少于 1 秒。
"""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

_spec = spec_from_file_location("solution_ex05", Path(__file__).with_name("solution.py"))
assert _spec and _spec.loader
_mod = module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Entry = _mod.Entry
select_window = _mod.select_window


def test_recent_keeps_latest():
    entries = [Entry("old one"), Entry("middle two"), Entry("new three")]
    assert select_window(entries, 2, policy="recent") == [entries[2]]


def test_sink_keeps_beginning_and_latest():
    entries = [Entry("system"), Entry("old context"), Entry("latest")]
    assert select_window(entries, 2, policy="sink") == [entries[0], entries[2]]


def test_pinned_keeps_middle_item():
    entries = [Entry("start"), Entry("important", pinned=True), Entry("latest")]
    assert select_window(entries, 3, policy="pinned") == entries


def test_invalid_budget():
    try:
        select_window([Entry("one")], 0)
    except ValueError:
        pass
    else:
        raise AssertionError("预算必须为正")


if __name__ == "__main__":
    test_recent_keeps_latest()
    test_sink_keeps_beginning_and_latest()
    test_pinned_keeps_middle_item()
    test_invalid_budget()
