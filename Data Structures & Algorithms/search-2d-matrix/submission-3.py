class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        num_rows, num_cols = len(matrix), len(matrix[0])
        lo, hi = 0, num_rows * num_cols - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            num = matrix[mid // num_cols][mid % num_cols]
            if num == target:
                return True
            elif num > target:
                hi = mid - 1
            else:
                lo = mid + 1
        return False
