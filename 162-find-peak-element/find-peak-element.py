
class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        l = 0
        h = len(nums) - 1

        while l <= h:
            m = (l + h) // 2

            if len(nums) == 1:
                return 0
            elif m == 0:
                if nums[m] > nums[m+1]:
                    return m
                else:
                    l = m + 1
            elif m == len(nums)-1:
                if nums[m] > nums[m-1]:
                    return m
                else:
                    h = m - 1
            elif nums[m] > nums[m-1] and nums[m] > nums[m+1]:
                return m
            elif nums[m] > nums[m-1]:
                l = m + 1
            else:
                h = m - 1

        return -1
