class Solution:
    def maximalRectangle(self, matrix: List[List[str]]) -> int:
        # apply Leetcode 84 1D to 2D
        def largestRectangleArea(heights):
            heights = [0] + heights + [0]
            ans = 0
            stack = []
            for i, h in enumerate(heights):
                while stack and heights[stack[-1]] > h:
                    height = heights[stack.pop()]
                    weight = i - stack[-1] - 1
                    ans = max(ans, height * weight)
                stack.append(i)
            return ans

        ans = 0
        rows, cols = len(matrix), len(matrix[0])
        heights = [0] * cols

        for r in range(rows):
            for c in range(cols):
                if matrix[r][c] == '1':
                    heights[c] += 1
                else:
                    heights[c] = 0
            row_max = largestRectangleArea(heights)
            ans = max(ans, row_max)
        return ans
    # O(mn) | O(n) m=rows, n=cols

