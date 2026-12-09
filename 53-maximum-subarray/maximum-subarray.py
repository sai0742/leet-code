class Solution:
    def maxSubArray(self, nums: list[int]) -> int:

        maxsum = float("-inf")
        curr = 0

        for i in range(len(nums)):
            curr += nums[i]

            if maxsum < curr :
                maxsum = curr

            if curr < 0:
                curr = 0
        return maxsum

