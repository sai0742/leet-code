class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        ans = []

        for x in nums1:
            start = nums2.index(x) + 1
            for y in nums2[start:]:
                if y > x:
                    ans.append(y)
                    break
            else:
                ans.append(-1)

        return ans
