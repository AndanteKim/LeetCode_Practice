class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        ans, pre = 1, [[1, 0] for _ in range(n)]
        
        for i in range(1, n):
            d = nums[i] - nums[i - 1]
            
            if pre[i - 1][1] == d:
                pre[i] = [pre[i - 1][0] + 1, d]
            else:
                pre[i] = [2, d]
            
            ans = max(ans, pre[i][0])
        
        if ans == n:
            return n

        ans += 1

        suf = [[1, 0] for _ in range(n)]
        
        for i in range(n - 2, -1, -1):
            d = nums[i + 1] - nums[i]

            if suf[i + 1][1] == d:
                suf[i] = [suf[i + 1][0] + 1, d]
            else:
                suf[i] = [2, d]
        
        for i in range(1, n - 1):
            d = nums[i + 1] - nums[i - 1]

            if d % 2 != 0:
                continue
            
            diff = d >> 1

            if pre[i - 1][1] == diff:
                ans = max(ans, pre[i - 1][0] + 2)
            
            if suf[i + 1][1] == diff:
                ans = max(ans, suf[i + 1][0] + 2)
            
            if pre[i - 1][1] == diff and suf[i + 1][1] == diff:
                ans = max(ans, pre[i - 1][0] + suf[i + 1][0] + 1)

        return ans
