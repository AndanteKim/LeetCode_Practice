class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n, ans = len(nums), 0
        st = []

        # Find min
        for right in range(n + 1):
            while st and (right == n or nums[st[-1]] >= nums[right]):
                mid = st.pop()
                left = -1 if not st else st[-1]
                ans -= nums[mid] * (mid - left) * (right - mid)
            st.append(right)

        st.clear()
        # Find max
        for right in range(n + 1):
            while st and (right == n or nums[st[-1]] <= nums[right]):
                mid = st.pop()
                left = -1 if not st else st[-1]
                ans += nums[mid] * (mid - left) * (right - mid)
            st.append(right)

        return ans