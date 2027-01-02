class Solution:
    def secondHighest(self, s: str) -> int:
        seen = set()

        for c in s:
            if c.isdigit():
                seen.add(ord(c) - 48)

        if len(seen) <= 1:
            return -1

        first_n, second_n = -1, -1
        for n in seen:
            if n > first_n:
                second_n, first_n = first_n, n
            elif n > second_n:
                second_n = n

        return second_n