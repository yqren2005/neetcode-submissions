class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows, cols = len(matrix), len(matrix[0])
        if not (matrix[0][0] <= target <= matrix[-1][-1]):
            return False
        
        lo = 0
        hi = rows * cols - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            r, c = divmod(mid, cols)
            if matrix[r][c] > target:
                hi = mid - 1
            elif matrix[r][c] < target:
                lo = mid + 1
            else:
                return True
        return False
        