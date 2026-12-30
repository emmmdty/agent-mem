# offline-ok
"""运行：python exercises/03_graph_retrieval/test_ex03.py
问题：验证关系图的一跳和两跳检索。
预计耗时：少于 1 秒。
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from importlib.util import module_from_spec, spec_from_file_location

_spec = spec_from_file_location("solution_ex03", Path(__file__).with_name("solution.py"))
assert _spec and _spec.loader
_solution = module_from_spec(_spec)
sys.modules[_spec.name] = _solution
_spec.loader.exec_module(_solution)
RelationGraph = _solution.RelationGraph


def test_two_hop_retrieval() -> None:
    graph = RelationGraph()
    graph.link("Alice", "项目A")
    graph.link("项目A", "结果B")
    graph.link("结果B", "噪声C")
    assert graph.within_hops("Alice", 1) == {"项目A"}
    assert graph.within_hops("Alice", 2) == {"项目A", "结果B"}


def test_unknown_start_does_not_mutate_graph() -> None:
    graph = RelationGraph()
    graph.link("Alice", "项目A")
    before = {node: set(neighbors) for node, neighbors in graph.edges.items()}
    assert graph.within_hops("missing") == set()
    assert graph.edges == before


if __name__ == "__main__":
    test_two_hop_retrieval()
    test_unknown_start_does_not_mutate_graph()
