# offline-ok
"""运行：python exercises/04_metrics/test_ex04.py
问题：核对“评测指标：别只看“有没有命中””的标准库参考实现。
预计耗时：约 20 分钟。
"""


def recall_at_k(retrieved: list[str], gold: set[str], k: int) -> float:
    if k < 0:
        raise ValueError("k 不能为负")
    if not gold:
        return 1.0 if not retrieved[:k] else 0.0
    return len(set(retrieved[:k]) & gold) / len(gold)


def mean_reciprocal_rank(retrieved_lists: list[list[str]], gold_sets: list[set[str]]) -> float:
    if len(retrieved_lists) != len(gold_sets):
        raise ValueError("检索列表和 gold 数量必须相同")
    reciprocal_ranks = []
    for retrieved, gold in zip(retrieved_lists, gold_sets, strict=True):
        rank = next((i for i, item in enumerate(retrieved, 1) if item in gold), None)
        reciprocal_ranks.append(0.0 if rank is None else 1 / rank)
    return sum(reciprocal_ranks) / len(reciprocal_ranks) if reciprocal_ranks else 0.0


def abstention_accuracy(predicted: list[bool], should_abstain: list[bool]) -> float:
    if len(predicted) != len(should_abstain):
        raise ValueError("预测和标签数量必须相同")
    if not predicted:
        return 0.0
    return sum(a == b for a, b in zip(predicted, should_abstain, strict=True)) / len(predicted)
