# offline-ok
"""题目 06：用 BM25 和排名融合找回专有名词。"""


def bm25_scores(docs: list[str], query: str) -> list[float]:
    """TODO 返回每篇文档的 BM25 分数。"""
    raise NotImplementedError


def reciprocal_rank_fusion(rankings: list[list[int]], *, k: int = 60) -> list[int]:
    """TODO 把多路“文档下标排名”融合成一个排名。"""
    raise NotImplementedError


def hybrid_search(docs: list[str], query: str, limit: int = 3) -> list[int]:
    """TODO 融合 BM25 和简单 token overlap 两路结果。"""
    raise NotImplementedError
