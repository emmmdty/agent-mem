# offline-ok
"""运行：python exercises/07_graph_ppr/test_ex07.py
问题：验证图上的 PPR 分数传播和未知种子边界。
预计耗时：少于 1 秒。
"""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

_spec = spec_from_file_location("solution_ex07", Path(__file__).with_name("solution.py"))
assert _spec and _spec.loader
_mod = module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Graph = _mod.Graph


def test_two_hop_node_receives_score():
    graph = Graph()
    graph.link("用户", "项目")
    graph.link("项目", "结果")
    scores = graph.personalized_rank({"用户"})
    assert scores["项目"] > 0 and scores["结果"] > 0


def test_nearer_node_ranks_higher():
    graph = Graph()
    graph.link("用户", "项目")
    graph.link("项目", "结果")
    scores = graph.personalized_rank({"用户"})
    assert scores["项目"] > scores["结果"]


def test_unknown_seed_returns_empty():
    graph = Graph()
    graph.link("a", "b")
    assert graph.personalized_rank({"missing"}) == {}


if __name__ == "__main__":
    test_two_hop_node_receives_score()
    test_nearer_node_ranks_higher()
    test_unknown_seed_returns_empty()
