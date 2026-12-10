class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        mapping = dict()
        for i, num in enumerate(nums):
            mapping[num] = i

        ans = nums[:]
        for u, v in operations:
            ans[mapping[u]] = v
            mapping[v] = mapping[u]
            del mapping[u]

        return ans

        