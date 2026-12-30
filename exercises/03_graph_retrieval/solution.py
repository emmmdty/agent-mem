# offline-ok
"""运行：python exercises/03_graph_retrieval/test_ex03.py
问题：核对“关系图检索：沿边走两步”的标准库参考实现。
预计耗时：约 20 分钟。
"""

from collections import defaultdict, deque


class RelationGraph:
    def __init__(self) -> None:
        self.edges: dict[str, set[str]] = defaultdict(set)

    def link(self, left: str, right: str) -> None:
        self.edges[left].add(right)
        self.edges[right].add(left)

    def within_hops(self, start: str, hops: int = 2) -> set[str]:
        if hops < 0:
            raise ValueError("hops 不能为负")
        seen = {start}
        queue = deque([(start, 0)])
        while queue:
            node, depth = queue.popleft()
            if depth == hops:
                continue
            for neighbor in self.edges.get(node, ()):
                if neighbor not in seen:
                    seen.add(neighbor)
                    queue.append((neighbor, depth + 1))
        seen.remove(start)
        return seen
