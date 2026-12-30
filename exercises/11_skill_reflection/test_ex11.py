# offline-ok
"""运行：python exercises/11_skill_reflection/test_ex11.py
问题：验证技能匹配、成功率和反思阈值。
预计耗时：少于 1 秒。
"""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

_spec = spec_from_file_location("solution_ex11", Path(__file__).with_name("solution.py"))
assert _spec and _spec.loader
_mod = module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Skill = _mod.Skill
SkillBook = _mod.SkillBook


def test_unused_skill_rate_is_zero():
    assert Skill("排查", "查询 很慢", ["看计划"]).success_rate == 0.0


def test_skill_matches_trigger_and_tracks_success():
    book = SkillBook()
    skill = book.distill("排查慢查询", "查询 很慢 定位", ["看执行计划"])
    assert book.find("查询 很慢") is skill
    book.record_use(skill, success=True)
    book.record_use(skill, success=False)
    assert skill.success_rate == 0.5


def test_reflection_waits_for_threshold_and_resets():
    book = SkillBook(reflect_threshold=3)
    book.add_event("读论文", importance=1)
    assert book.reflect() is None
    book.add_event("做实验", importance=2)
    result = book.reflect()
    assert result and "读论文" in result and "做实验" in result
    assert book.reflect() is None


def test_steps_are_not_used_for_matching():
    book = SkillBook()
    book.distill("排查", "查询 很慢", ["检查索引"])
    assert book.find("检查索引") is None


def test_record_use_rejects_equal_skill_from_outside_book():
    book = SkillBook()
    stored = book.distill("排查", "查询 很慢", ["检查索引"])
    outsider = Skill(stored.name, stored.trigger, list(stored.steps))
    try:
        book.record_use(outsider, success=True)
    except ValueError:
        pass
    else:
        raise AssertionError("不能记录不属于该技能库的同值对象")
    assert stored.uses == 0


if __name__ == "__main__":
    test_unused_skill_rate_is_zero()
    test_skill_matches_trigger_and_tracks_success()
    test_reflection_waits_for_threshold_and_resets()
    test_steps_are_not_used_for_matching()
    test_record_use_rejects_equal_skill_from_outside_book()
