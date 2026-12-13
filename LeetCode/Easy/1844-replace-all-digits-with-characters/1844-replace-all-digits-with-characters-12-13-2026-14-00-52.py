class Solution:
    def replaceDigits(self, s: str) -> str:
        ans, prev = "", ''

        for i, c in enumerate(s):
            if i % 2:
                ans += chr(ord(prev) + (ord(c) - 48))
            else:
                ans += c
                prev = c

        return ans