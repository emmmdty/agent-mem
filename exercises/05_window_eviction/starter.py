# offline-ok
"""题目 05：在固定 token 预算里选择应该留下的记忆。"""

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
