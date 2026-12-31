class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        counter = Counter(arr)

        for i, s in enumerate(arr):
            if counter[s] == 1:
                k -= 1
            
            if k == 0:
                return s


        return ""