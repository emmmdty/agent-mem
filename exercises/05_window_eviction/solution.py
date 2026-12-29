# offline-ok
"""运行：python exercises/05_window_eviction/test_ex05.py
问题：核对“窗口淘汰：预算不够时留下谁”的标准库参考实现。
预计耗时：约 20 分钟。
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Entry:
    text: str
    pinned: bool = False


def _cost(entry: Entry) -> int:
    return max(1, len(entry.text.split()))


def select_window(
    entries: list[Entry], budget: int, *, policy: str = "recent", sink: int = 1
) -> list[Entry]:
    if budget <= 0:
        raise ValueError("budget 必须为正")
    if policy not in {"recent", "sink", "pinned"}:
        raise ValueError("policy 必须是 recent、sink 或 pinned")
    if sink < 0:
        raise ValueError("sink 不能为负")

    required: set[int] = set()
    if policy in {"sink", "pinned"}:
        required.update(range(min(sink, len(entries))))
    if policy == "pinned":
        required.update(i for i, entry in enumerate(entries) if entry.pinned)

    chosen: set[int] = set()
    used = 0
    for index in sorted(required):
        cost = _cost(entries[index])
        if used + cost > budget:
            raise ValueError("必须保留的条目超过预算")
        chosen.add(index)
        used += cost

    for index in range(len(entries) - 1, -1, -1):
        if index in chosen:
            continue
        cost = _cost(entries[index])
        if used + cost <= budget:
            chosen.add(index)
            used += cost

    return [entry for index, entry in enumerate(entries) if index in chosen]
