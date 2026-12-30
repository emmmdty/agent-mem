# offline-ok
"""运行：python exercises/04_metrics/test_ex04.py
问题：自己补全“评测指标：别只看“有没有命中””中的接口。
预计耗时：约 20 分钟。
"""


def recall_at_k(retrieved: list[str], gold: set[str], k: int) -> float:
    # TODO: 只看前 k 个结果，计算命中的 gold 占比。
    # TODO: 找每道题第一条命中的排名，再求倒数平均。
    # TODO: 逐项比较预测和标签。
    raise NotImplementedError


def mean_reciprocal_rank(retrieved_lists: list[list[str]], gold_sets: list[set[str]]) -> float:
    raise NotImplementedError


def abstention_accuracy(predicted: list[bool], should_abstain: list[bool]) -> float:
    raise NotImplementedError
