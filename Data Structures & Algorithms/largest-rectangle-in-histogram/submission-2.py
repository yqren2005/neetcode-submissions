class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # monotonic increasing stack, O(n)|O(n)
        max_area = 0
        n = len(heights)
        stack = []
        leftMin = [-1] * n
        for i in range(n):
            while stack and heights[stack[-1]] >= heights[i]:
                stack.pop()
            if stack:
                leftMin[i] = stack[-1] #smaller ht left to i, exclude
            stack.append(i)

        stack = []
        rightMin = [n] * n
        for i in range(n - 1, -1, -1):
            while stack and heights[stack[-1]] >= heights[i]:
                stack.pop()
            if stack:
                rightMin[i] = stack[-1] #smaller ht right to i, exclude
            stack.append(i)

        for i in range(n):
            # (right - 1) - (left + 1) - 1
            area = (rightMin[i] - leftMin[i] - 1) * heights[i]
            max_area = max(max_area, area)
        return max_area


