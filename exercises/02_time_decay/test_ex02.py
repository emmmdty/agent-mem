# offline-ok
"""运行：python exercises/02_time_decay/test_ex02.py
问题：验证半衰期衰减和参数校验。
预计耗时：少于 1 秒。
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from datetime import datetime, timedelta, timezone
from importlib.util import module_from_spec, spec_from_file_location

_spec = spec_from_file_location("solution_ex02", Path(__file__).with_name("solution.py"))
assert _spec and _spec.loader
_solution = module_from_spec(_spec)
sys.modules[_spec.name] = _solution
_spec.loader.exec_module(_solution)
decay_score = _solution.decay_score


def test_half_life() -> None:
    now = datetime(2026, 1, 15, tzinfo=timezone.utc)
    old = now - timedelta(days=30)
    assert abs(decay_score(1.0, old, now, 30) - 0.5) < 1e-9
    assert decay_score(1.0, now, now, 30) == 1.0
    assert decay_score(1.0, now + timedelta(days=3), now, 30) == 1.0


def test_invalid_half_life() -> None:
    try:
        decay_score(1, datetime.now(timezone.utc), datetime.now(timezone.utc), 0)
    except ValueError:
        pass
    else:
        raise AssertionError("半衰期必须为正")


if __name__ == "__main__":
    test_half_life()
    test_invalid_half_life()
