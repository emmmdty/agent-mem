# offline-ok
"""运行：python exercises/07_graph_ppr/test_ex07.py
问题：自己补全“图记忆：用 PPR 走两跳”中的接口。
预计耗时：约 30 分钟。
"""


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
