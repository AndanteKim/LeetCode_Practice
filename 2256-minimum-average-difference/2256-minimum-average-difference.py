class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        prefix, suffix, n = 0, sum(nums), len(nums)
        ans, prefix_cnt, suffix_cnt = -1, 0, n
        min_diff = float('inf')

        for i, num in enumerate(nums):
            prefix += num
            prefix_cnt += 1
            suffix -= num
            suffix_cnt -= 1

            prefix_avg, suffix_avg = prefix // prefix_cnt, 0 if suffix_cnt == 0 else suffix // suffix_cnt
            diff = abs(prefix_avg - suffix_avg)
            if min_diff > diff:
                min_diff, ans = diff, i

        return ans