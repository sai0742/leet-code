class Solution:
    def hammingWeight(self, n: int) -> int:
        
        num = bin(n)
        count = num.count("1")
        return count