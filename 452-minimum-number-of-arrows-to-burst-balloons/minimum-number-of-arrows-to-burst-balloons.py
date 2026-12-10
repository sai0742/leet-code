class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        count = 1
        n = len(points)
        points.sort(key = lambda x: x[0])
        end = points[0][1]
        for i in range (1,n):
            if points[i][0] > end:
                count += 1
                end = points[i][1]
            else:
                end = min(end,points[i][1])
        return count


