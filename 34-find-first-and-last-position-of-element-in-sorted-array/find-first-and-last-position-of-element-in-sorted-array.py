class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        l = 0
        h = len(nums) - 1
        temp = -1
        while l <= h:
            m = (l + h)//2

            if nums[m] == target:
                temp = m
                h = m - 1
            elif nums[m] < target:
                l = m + 1
            else:
                h = m - 1
        
        first = temp
        l = 0
        h = len(nums)-1

        while l <= h:
            m = (l+h)//2

            if nums[m] == target:
                temp = m
                l = m + 1
            elif nums[m] < target:
                l = m + 1
            else:
                h = m - 1

        return[first,temp]

        
