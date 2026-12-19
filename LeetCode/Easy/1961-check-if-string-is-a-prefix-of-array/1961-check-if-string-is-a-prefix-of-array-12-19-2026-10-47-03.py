class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        m, i = len(s), 0

        for word in words:
            for c in word:
                if i < m and s[i] == c:
                    i += 1
                else:
                    return False
            if i == m:
                return True

        return True if i == m else False