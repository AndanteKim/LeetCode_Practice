class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        nodes = dict()

        for u, v in edges:
            nodes[u] = nodes.get(u, 0) + 1
            nodes[v] = nodes.get(v, 0) + 1

        e = len(edges)
        for node, cnt in nodes.items():
            if cnt == e:
                return node

        return -1