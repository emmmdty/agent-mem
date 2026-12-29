# offline-ok
"""运行：python exercises/08_temporal_facts/test_ex08.py
问题：验证记录时间、生效时间和历史查询。
预计耗时：少于 1 秒。
"""

from datetime import datetime, timedelta, timezone
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

_spec = spec_from_file_location("solution_ex08", Path(__file__).with_name("solution.py"))
assert _spec and _spec.loader
_mod = module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Timeline = _mod.Timeline

NOW = datetime(2026, 1, 15, tzinfo=timezone.utc)


def test_recorded_and_valid_time_are_different():
    timeline = Timeline()
    future = NOW + timedelta(days=30)
    timeline.add("雇主", "长风科技", recorded_at=NOW, valid_from=future)
    assert timeline.current("雇主", as_of=NOW) is None
    assert timeline.current("雇主", as_of=future).value == "长风科技"


def test_new_fact_invalidates_old_but_keeps_history():
    timeline = Timeline()
    timeline.add("雇主", "星辰银行", recorded_at=NOW)
    later = NOW + timedelta(days=10)
    timeline.add("雇主", "长风科技", recorded_at=later)
    assert timeline.current("雇主", as_of=NOW + timedelta(days=3)).value == "星辰银行"
    assert timeline.current("雇主", as_of=later).value == "长风科技"
    assert len(timeline.history("雇主")) == 2


def test_late_imported_fact_does_not_overlap_future_fact():
    timeline = Timeline()
    later = NOW + timedelta(days=10)
    timeline.add("雇主", "长风科技", recorded_at=later)
    timeline.add("雇主", "星辰银行", recorded_at=NOW)
    assert timeline.current("雇主", as_of=NOW + timedelta(days=3)).value == "星辰银行"
    assert timeline.current("雇主", as_of=later).value == "长风科技"


def test_unknown_predicate_returns_none():
    assert Timeline().current("居住地", as_of=NOW) is None


if __name__ == "__main__":
    test_recorded_and_valid_time_are_different()
    test_new_fact_invalidates_old_but_keeps_history()
    test_late_imported_fact_does_not_overlap_future_fact()
    test_unknown_predicate_returns_none()
