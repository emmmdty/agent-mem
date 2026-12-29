# offline-ok
"""🟢 题目 02：实现可解释的时间衰减分数。"""

from datetime import datetime


def decay_score(
    base_score: float, created_at: datetime, now: datetime, half_life_days: float
) -> float:
    """半衰期表示：经过 half_life_days 后，分数变成一半。"""
    # TODO: 用 0.5 ** (age / half_life_days) 计算衰减。
    raise NotImplementedError
