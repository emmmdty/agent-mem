"""🟡 题目 04：实现三个不依赖 LLM 的记忆评测指标。"""


def recall_at_k(retrieved: list[str], gold: set[str], k: int) -> float:
    raise NotImplementedError


def mean_reciprocal_rank(retrieved_lists: list[list[str]], gold_sets: list[set[str]]) -> float:
    raise NotImplementedError


def abstention_accuracy(predicted: list[bool], should_abstain: list[bool]) -> float:
    raise NotImplementedError
