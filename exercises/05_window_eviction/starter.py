# offline-ok
"""运行：python exercises/05_window_eviction/test_ex05.py
问题：自己补全“窗口淘汰：预算不够时留下谁”中的接口。
预计耗时：约 20 分钟。
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Entry:
    text: str
    pinned: bool = False


def select_window(
    entries: list[Entry], budget: int, *, policy: str = "recent", sink: int = 1
) -> list[Entry]:
    """TODO 返回窗口内的条目，保持原来的时间顺序。

    ``recent`` 只从最新往前填，``sink`` 还要保留开头 sink 条，
    ``pinned`` 在此基础上保留 pinned 条目。教学版 token 数是空格分词数。
    """
    raise NotImplementedError
