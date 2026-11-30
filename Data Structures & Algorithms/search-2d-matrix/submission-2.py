class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m, n = len(matrix), len(matrix[0])
        lo, hi = 0, m * n - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            num = matrix[mid // n][mid % n]
            if num == target:
                return True
            elif num > target:
                hi = mid - 1
            else:
                lo = mid + 1
        return False