class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        graph = defaultdict(list)
        for u, v in pairs:
            graph[u].append(v)
            graph[v].append(u)

        n = len(s)
        visited = [False] * n
        ans = list(s)

        for i in range(n):
            if visited[i]:
                continue

            # collect all indices in this component (iterative DFS)
            indices = []
            stack = [i]
            visited[i] = True
            while stack:
                node = stack.pop()
                indices.append(node)
                for neighbor in graph[node]:
                    if not visited[neighbor]:
                        visited[neighbor] = True
                        stack.append(neighbor)

            # smallest chars go to smallest indices
            indices.sort()
            chars = sorted(s[j] for j in indices)
            for j, ch in zip(indices, chars):
                ans[j] = ch

        return "".join(ans)