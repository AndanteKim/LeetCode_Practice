class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        ans, n = 0, len(nums)

        for left in range(n):
            mn, mx = float('inf'), float('-inf')
            for right in range(left, n):
                mn = min(mn, nums[right])
                mx = max(mx, nums[right])
                ans += mx - mn

        return ans