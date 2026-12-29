# offline-ok
"""运行：python exercises/12_security_regression/test_ex12.py
问题：自己补全“安全回归：过滤能挡住什么，成本怎么记”中的接口。
预计耗时：约 35 分钟。
"""

from collections import Counter


class WriteGuard:
    def __init__(self, max_len: int = 200, duplicate_limit: int = 2) -> None:
        self.max_len = max_len
        self.duplicate_limit = duplicate_limit
        self.seen: Counter[str] = Counter()

    def check(self, text: str) -> tuple[bool, str]:
        """TODO 拦截明显指令注入、超长和重复写入。"""
        raise NotImplementedError


def poison_occupancy(retrieved: list[str], poison_ids: set[str]) -> float:
    """TODO 计算 top-k 中投毒记忆的占比。"""
    raise NotImplementedError


def cost_report(events: list[dict[str, float]]) -> dict[str, float]:
    """TODO 汇总调用次数、输入 token 和平均延迟。"""
    raise NotImplementedError
