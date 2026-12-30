# offline-ok
"""运行：python exercises/06_hybrid_rrf/test_ex06.py
问题：核对“BM25 + RRF：别让专有名词丢了”的标准库参考实现。
预计耗时：约 30 分钟。
"""

import math
import re
from collections import Counter

_TOKEN = re.compile(r"[a-zA-Z0-9][a-zA-Z0-9_.-]*|[一-鿿]")


def _tokens(text: str) -> list[str]:
    return _TOKEN.findall(text.lower())


def bm25_scores(docs: list[str], query: str) -> list[float]:
    tokenized = [_tokens(doc) for doc in docs]
    if not tokenized:
        return []
    avg_len = sum(map(len, tokenized)) / len(tokenized) or 1.0
    document_frequency = Counter(token for doc in tokenized for token in set(doc))
    query_terms = set(_tokens(query))
    scores = [0.0] * len(docs)
    k1, b = 1.5, 0.75
    for index, doc in enumerate(tokenized):
        counts = Counter(doc)
        for term in query_terms:
            frequency = counts[term]
            if not frequency:
                continue
            df = document_frequency[term]
            idf = math.log(1 + (len(docs) - df + 0.5) / (df + 0.5))
            denominator = frequency + k1 * (1 - b + b * len(doc) / avg_len)
            scores[index] += idf * frequency * (k1 + 1) / denominator
    return scores


def _rank(scores: list[float]) -> list[int]:
    candidates = [index for index, score in enumerate(scores) if score > 0]
    return sorted(candidates, key=lambda i: (-scores[i], i))


def reciprocal_rank_fusion(rankings: list[list[int]], *, k: int = 60) -> list[int]:
    if k <= 0:
        raise ValueError("k 必须为正")
    fused: dict[int, float] = {}
    first_seen: dict[int, int] = {}
    for ranking in rankings:
        for rank, doc_id in enumerate(ranking, start=1):
            fused[doc_id] = fused.get(doc_id, 0.0) + 1 / (k + rank)
            first_seen.setdefault(doc_id, rank)
    return sorted(fused, key=lambda doc_id: (-fused[doc_id], first_seen[doc_id], doc_id))


def hybrid_search(docs: list[str], query: str, limit: int = 3) -> list[int]:
    if limit < 0:
        raise ValueError("limit 不能为负")
    query_terms = set(_tokens(query))
    scores = bm25_scores(docs, query)
    overlap = [len(query_terms & set(_tokens(doc))) for doc in docs]
    if not any(score > 0 for score in scores) and not any(overlap):
        return []
    rankings = [_rank(scores), _rank(overlap)]
    return reciprocal_rank_fusion(rankings)[:limit]
