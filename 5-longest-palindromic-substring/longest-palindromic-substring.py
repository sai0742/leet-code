
class Solution:
    def longestPalindrome(self, s: str) -> str:
        m = 0
        l = 0
        r = 0

        for curr in range(len(s)):
            i = curr
            j = curr

            while i >= 0 and j < len(s) and s[i] == s[j]:
                x = (j - i) + 1

                if x > m:
                    l, r = i, j
                    m = x

                i -= 1
                j += 1

            i = curr
            j = curr + 1

            while i >= 0 and j < len(s) and s[i] == s[j]:
                x = (j - i) + 1

                if x > m:
                    l, r = i, j
                    m = x

                i -= 1
                j += 1

        return s[l:r + 1]
