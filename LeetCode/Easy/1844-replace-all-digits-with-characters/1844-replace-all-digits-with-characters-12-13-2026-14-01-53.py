class Solution:
    def replaceDigits(self, s: str) -> str:
        n, ans = len(s), list(s)

        for i in range(1, n, 2):
            ans[i] = chr(ord(ans[i - 1]) + int(ans[i]))

        return "".join(ans)