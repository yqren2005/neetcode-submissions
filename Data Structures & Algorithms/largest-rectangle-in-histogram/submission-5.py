class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # handle edge cases easier
        heights = [0] + heights + [0]
        stack = []
        ans = 0
        for i, h in enumerate(heights):
            while stack and heights[stack[-1]] > h:
                height = heights[stack.pop()]
                weight = i - stack[-1] - 1
                area = height * weight
                ans = max(ans, area)
            stack.append(i)
        return ans

        # O(n) | O(n)

        