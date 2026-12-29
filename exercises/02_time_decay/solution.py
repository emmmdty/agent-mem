# offline-ok
"""运行：python exercises/02_time_decay/test_ex02.py
问题：核对“时间衰减：把“最近”写成公式”的标准库参考实现。
预计耗时：约 15 分钟。
"""

import math
from datetime import datetime


def decay_score(
    base_score: float, created_at: datetime, now: datetime, half_life_days: float
) -> float:
    if half_life_days <= 0:
        raise ValueError("half_life_days 必须为正")
    age_days = max(0.0, (now - created_at).total_seconds() / 86400)
    return base_score * math.pow(0.5, age_days / half_life_days)
