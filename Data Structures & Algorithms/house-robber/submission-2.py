class Solution:
    def rob(self, nums: List[int]) -> int:
        ans = [0] * len(nums)
        for i in range(len(nums)):
            if i == 0:
                ans[i] = nums[i]
            elif i == 1:
                ans[i] = max(nums[i], ans[i-1])
            else:
                ans[i] = max(nums[i] + ans[i-2], ans[i-1])
        return ans[i]
