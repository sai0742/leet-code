class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        d = {}

        for i in range(len(nums)):
            if nums[i] not in d:
                d[nums[i]] = 1
            else:
                d[nums[i]] += 1

            if max(d.values())  > len(nums)//2:
                return max(d,key=d.get)

