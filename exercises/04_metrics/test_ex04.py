# offline-ok
"""运行：python exercises/04_metrics/test_ex04.py
问题：验证召回率、MRR 和拒答准确率。
预计耗时：少于 1 秒。
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from importlib.util import module_from_spec, spec_from_file_location

_spec = spec_from_file_location("solution_ex04", Path(__file__).with_name("solution.py"))
assert _spec and _spec.loader
_solution = module_from_spec(_spec)
sys.modules[_spec.name] = _solution
_spec.loader.exec_module(_solution)
abstention_accuracy = _solution.abstention_accuracy
mean_reciprocal_rank = _solution.mean_reciprocal_rank
recall_at_k = _solution.recall_at_k


def test_empty_abstention_set_is_zero() -> None:
    assert abstention_accuracy([], []) == 0.0


def test_negative_k_is_rejected() -> None:
    try:
        recall_at_k(["a"], {"a"}, -1)
    except ValueError:
        pass
    else:
        raise AssertionError("k 不能为负")


def test_metrics() -> None:
    assert recall_at_k(["a", "x", "b"], {"a", "b"}, 2) == 0.5
    assert mean_reciprocal_rank([["x", "a"], ["b"]], [{"a"}, {"b"}]) == 0.75
    assert abstention_accuracy([True, False, True], [True, True, True]) == 2 / 3


if __name__ == "__main__":
    test_empty_abstention_set_is_zero()
    test_negative_k_is_rejected()
    test_metrics()
