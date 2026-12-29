# offline-ok
"""题目 07：让相关性沿图的边传播。"""


class Graph:
    def __init__(self) -> None:
        self.edges: dict[str, set[str]] = {}

    def link(self, left: str, right: str) -> None:
        """TODO 建立无向边。"""
        raise NotImplementedError

    def personalized_rank(
        self, seeds: set[str], *, damping: float = 0.85, steps: int = 20
    ) -> dict[str, float]:
        """TODO 返回从 seeds 出发的 Personalized PageRank 分数。"""
        raise NotImplementedError
