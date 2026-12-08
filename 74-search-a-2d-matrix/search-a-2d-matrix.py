class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        r = len(matrix)
        c = len(matrix[0])

        l = 0
        h = r * c - 1

        while l <= h:
            m = (l + h) // 2

            if matrix[m // c][m % c] == target:
                return True
            elif matrix[m // c][m % c] < target:
                l = m + 1
            else:
                h = m - 1

        return False