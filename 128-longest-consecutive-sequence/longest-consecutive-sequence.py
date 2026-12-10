class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:

        s = set(nums)
        maxc = 0

        for i in s:
            if i - 1 not in s:
                count = 1
                curr = i

                while curr + 1 in s:
                    curr += 1
                    count += 1

                maxc = max(maxc, count)

        return maxc