# offline-ok
"""运行：python exercises/03_graph_retrieval/test_ex03.py
问题：自己补全“关系图检索：沿边走两步”中的接口。
预计耗时：约 20 分钟。
"""

from collections import defaultdict


class RelationGraph:
    def __init__(self) -> None:
        self.edges: dict[str, set[str]] = defaultdict(set)

    def link(self, left: str, right: str) -> None:
        """建立无向关系。"""
        # TODO: 为两个方向各加入一条边。
        # TODO: 用队列记录节点和当前深度。
        raise NotImplementedError

    def within_hops(self, start: str, hops: int = 2) -> set[str]:
        """返回 start 出发 hops 跳内的节点，不包含 start。"""
        raise NotImplementedError
