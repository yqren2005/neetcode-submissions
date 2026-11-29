class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows, cols = len(matrix), len(matrix[0])

        # find the line
        i = 0
        while i < rows:
            if matrix[i][0] <= target <= matrix[i][cols-1]:
                if target == matrix[i][0]:
                    return True
                if target == matrix[i][cols-1]:
                    return True
                break
            i += 1

        if i == rows:
            return False
        
        lo, hi = 0, cols-1
        while lo <= hi:
            mid = (lo + hi) // 2
            if matrix[i][mid] > target:
                hi = mid - 1
            elif matrix[i][mid] < target:
                lo = mid + 1
            else:
                return True
        return False

        