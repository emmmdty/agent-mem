# offline-ok
"""运行：python exercises/06_hybrid_rrf/test_ex06.py
问题：验证 BM25、RRF 和无关查询拒答。
预计耗时：少于 1 秒。
"""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

_spec = spec_from_file_location("solution_ex06", Path(__file__).with_name("solution.py"))
assert _spec and _spec.loader
_mod = module_from_spec(_spec)
_spec.loader.exec_module(_mod)
bm25_scores = _mod.bm25_scores
hybrid_search = _mod.hybrid_search
reciprocal_rank_fusion = _mod.reciprocal_rank_fusion


def test_rare_identifier_gets_bm25_score():
    scores = bm25_scores(["项目 XR-2049 已上线", "项目 XR-2050 已上线"], "XR-2049")
    assert scores[0] > scores[1]


def test_rrf_rewards_document_in_both_lists():
    assert reciprocal_rank_fusion([[1, 0], [1, 2]])[0] == 1


def test_hybrid_returns_document_indexes():
    docs = ["蓝色咖啡杯", "订单 XR-2049 已完成", "天气晴朗"]
    assert hybrid_search(docs, "XR-2049", limit=1) == [1]


def test_hybrid_excludes_zero_score_documents():
    docs = ["蓝色咖啡杯", "订单 XR-2049 已完成", "天气晴朗"]
    assert hybrid_search(docs, "XR-2049", limit=3) == [1]


def test_unrelated_query_returns_no_result():
    docs = ["蓝色咖啡杯", "订单 XR-2049 已完成"]
    assert hybrid_search(docs, "火星探测器", limit=3) == []


def test_invalid_rrf_k():
    try:
        reciprocal_rank_fusion([[0]], k=0)
    except ValueError:
        pass
    else:
        raise AssertionError("RRF 的 k 必须为正")


if __name__ == "__main__":
    test_rare_identifier_gets_bm25_score()
    test_rrf_rewards_document_in_both_lists()
    test_hybrid_returns_document_indexes()
    test_unrelated_query_returns_no_result()
    test_hybrid_excludes_zero_score_documents()
    test_invalid_rrf_k()
