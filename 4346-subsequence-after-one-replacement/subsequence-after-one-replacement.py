
class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:

        a = 0
        b = 0
        n = len(s)

        for c in t:

            na = a
            nb = b

            if a < n and s[a] == c:
                na = a + 1

            if b < n and s[b] == c:
                nb = b + 1

            if a < n:
                nb = max(nb, a + 1)

            a = na
            b = nb

        return a == n or b == n
