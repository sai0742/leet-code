class Solution:
    def maxProduct(self, nums: List[int]) -> int:

        first = 0
        second = 0

        for i in nums:
            val = abs(i)
            if first < val:
                second = first
                first = val
            elif val > second:
                second = val

        arr = [first, second]

        count = 0
        for i in arr:
            if i < 0:
                count += 1
        if first == 0 or second == 0:
            return 0
            

        elif count%2 == 0:
            return first*second*(10**5)
        
        elif count%2 == 1:
            return first*second*(-10**5)
