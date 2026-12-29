# offline-ok
"""运行：python exercises/09_agentic_update/test_ex09.py
问题：验证 ADD、UPDATE、NOOP 和反思隔离。
预计耗时：少于 1 秒。
"""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

_spec = spec_from_file_location("solution_ex09", Path(__file__).with_name("solution.py"))
assert _spec and _spec.loader
_mod = module_from_spec(_spec)
_spec.loader.exec_module(_mod)
AgenticJournal = _mod.AgenticJournal


def test_add_noop_and_update_are_distinct():
    journal = AgenticJournal()
    assert journal.ingest("我喜欢蓝色", {"偏好"}).action == "ADD"
    assert journal.ingest("我喜欢蓝色", {"偏好"}).action == "NOOP"
    decision = journal.ingest("我更喜欢绿色", {"偏好"})
    assert decision.action == "UPDATE"
    assert journal.records[0].active is False


def test_update_keeps_source_link():
    journal = AgenticJournal()
    journal.ingest("旧项目", {"工作"})
    journal.ingest("新项目", {"工作"})
    assert journal.records[-1].source_ids == [0]


def test_reflection_is_not_a_note_input():
    journal = AgenticJournal()
    journal.ingest("读论文", {"学习"})
    journal.ingest("整理项目", {"项目"})
    reflection = journal.reflect()
    assert reflection and reflection.kind == "reflection"
    assert "学习" in reflection.text
    assert journal.reflect() is None
    assert len([r for r in journal.records if r.kind == "reflection"]) == 1


def test_reflection_needs_enough_notes():
    journal = AgenticJournal()
    journal.ingest("只有一条", {"生活"})
    assert journal.reflect() is None


if __name__ == "__main__":
    test_add_noop_and_update_are_distinct()
    test_update_keeps_source_link()
    test_reflection_is_not_a_note_input()
    test_reflection_needs_enough_notes()
