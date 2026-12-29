# offline-ok
"""运行：python exercises/02_time_decay/test_ex02.py
问题：自己补全“时间衰减：把“最近”写成公式”中的接口。
预计耗时：约 15 分钟。
"""

from datetime import datetime


def decay_score(
    base_score: float, created_at: datetime, now: datetime, half_life_days: float
) -> float:
    """半衰期表示：经过 half_life_days 后，分数变成一半。"""
    # TODO: 用 0.5 ** (age / half_life_days) 计算衰减。
    raise NotImplementedError
