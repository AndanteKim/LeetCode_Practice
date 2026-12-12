class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        if nums[0] == 0 and nums[-1] == 0:
            return 0

        ans, m = 1, len(nums)
        i, j, cnt = 0, m - 1, 0

        while i < j and cnt < 2:
            if abs(nums[i]) < abs(nums[j]):
                ans *= nums[j]
                j -= 1
            else:
                ans *= nums[i]
                i += 1
            cnt += 1

        return -ans * (10 ** 5) if ans < 0 else ans * (10 ** 5)