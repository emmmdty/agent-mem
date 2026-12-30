# offline-ok
"""运行：python exercises/07_graph_ppr/test_ex07.py
问题：核对“图记忆：用 PPR 走两跳”的标准库参考实现。
预计耗时：约 30 分钟。
"""


class Graph:
    def __init__(self) -> None:
        self.edges: dict[str, set[str]] = {}

    def link(self, left: str, right: str) -> None:
        self.edges.setdefault(left, set()).add(right)
        self.edges.setdefault(right, set()).add(left)

    def personalized_rank(
        self, seeds: set[str], *, damping: float = 0.85, steps: int = 20
    ) -> dict[str, float]:
        if not 0 <= damping <= 1:
            raise ValueError("damping 必须在 0 和 1 之间")
        if steps < 1:
            raise ValueError("steps 必须为正")
        known = set(self.edges)
        seeds = seeds & known
        if not seeds:
            return {}
        restart = {node: 1 / len(seeds) if node in seeds else 0.0 for node in known}
        rank = restart.copy()
        for _ in range(steps):
            next_rank = {node: (1 - damping) * restart[node] for node in known}
            for node, score in rank.items():
                neighbors = self.edges[node]
                if not neighbors:
                    next_rank[node] += damping * score
                    continue
                share = damping * score / len(neighbors)
                for neighbor in neighbors:
                    next_rank[neighbor] += share
            rank = next_rank
        return dict(sorted(rank.items(), key=lambda item: (-item[1], item[0])))
