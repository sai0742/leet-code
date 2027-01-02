class Solution:
    def secondHighest(self, s: str) -> int:
        ans = set()
        final = []
        
        for i in s:
            if i.isdigit():
                ans.add(i)
        
        for i in ans:
            if i < max(ans):
                final.append(i)
        if len(final) == 0:
            return -1
        else:
            return int(max(final))
