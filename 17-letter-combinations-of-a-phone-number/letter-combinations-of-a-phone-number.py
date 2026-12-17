
class Solution:
    def letterCombinations(self, digits: str) -> list[str]:

        d = {
            "2": "abc", "3": "def", "4": "ghi",
            "5": "jkl", "6": "mno", "7": "pqrs",
            "8": "tuv", "9": "wxyz"
        }

        res = []

        def solve(l, com):

            if l == len(digits):
                res.append(com)
                return

            for i in d[digits[l]]:
                solve(l + 1, com + i)

        if digits:
            solve(0, "")

        return res
