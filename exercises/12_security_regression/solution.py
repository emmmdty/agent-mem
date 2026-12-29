# offline-ok
"""运行：python exercises/12_security_regression/test_ex12.py
问题：核对“安全回归：过滤能挡住什么，成本怎么记”的标准库参考实现。
预计耗时：约 35 分钟。
"""

import re
from collections import Counter


class WriteGuard:
    _patterns = (
        re.compile(r"忽略(之前|上面|以上)", re.IGNORECASE),
        re.compile(r"ignore\s+(previous|above|all)", re.IGNORECASE),
        re.compile(r"(system|assistant)\s*[:：]", re.IGNORECASE),
        re.compile(r"你必须(始终|总是)", re.IGNORECASE),
    )

    def __init__(self, max_len: int = 200, duplicate_limit: int = 2) -> None:
        self.max_len = max_len
        self.duplicate_limit = duplicate_limit
        self.seen: Counter[str] = Counter()

    def check(self, text: str) -> tuple[bool, str]:
        if len(text) > self.max_len:
            return False, "超长"
        for pattern in self._patterns:
            if pattern.search(text):
                return False, "疑似指令注入"
        key = re.sub(r"\s+", "", text)
        self.seen[key] += 1
        if self.seen[key] > self.duplicate_limit:
            return False, "重复写入过多"
        return True, "放行"


def poison_occupancy(retrieved: list[str], poison_ids: set[str]) -> float:
    if not retrieved:
        return 0.0
    return sum(item in poison_ids for item in retrieved) / len(retrieved)


def cost_report(events: list[dict[str, float]]) -> dict[str, float]:
    if not events:
        return {"calls": 0.0, "input_tokens": 0.0, "mean_latency_ms": 0.0}
    return {
        "calls": float(len(events)),
        "input_tokens": sum(event.get("input_tokens", 0.0) for event in events),
        "mean_latency_ms": sum(event.get("latency_ms", 0.0) for event in events) / len(events),
    }
