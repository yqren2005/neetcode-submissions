class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # Kadane's algorithm - The classic O(n) solution for maximum subarray problems using dynamic programming
        rsum = 0
        ans = float('-inf')
        for n in nums:
            if rsum < 0:
                rsum = 0
            rsum += n
            ans = max(ans, rsum)
        return ans

    # O(n) | O(1)

