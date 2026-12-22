class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        n, freq = len(s), Counter(s)
        ans, cnts = 0, [(f, c) for c, f in freq.items()]
        heapify(cnts)

        while len(cnts) > k:
            f, c = heappop(cnts)
            ans += f

        return ans