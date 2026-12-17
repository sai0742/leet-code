class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:

        def solve(i,left,path):
            if left == 0:
                return [path]
            if left < 0 or i == len(candidates):
                return []

            return solve(i,left-candidates[i],path+[candidates[i]]) + solve(i+1,left,path)

        return solve(0,target,[])
