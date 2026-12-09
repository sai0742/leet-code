class Solution:
    def canJump(self, nums: list[int]) -> bool:
        petrol = 0
        for i in nums:
            if petrol < 0:
                return False
            elif i > petrol:
                petrol = i
            petrol -= 1
        return True