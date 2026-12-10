class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        sort1 = "".join(sorted(s))
        sort2 = "".join(sorted(t))

        if len(s) != len(t):
            return False
            

        for i in range(len(s)):
            if sort1[i] != sort2[i]:
                return False
            
        return True

        