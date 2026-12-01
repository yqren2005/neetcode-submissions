class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # O(n^2)
        n = len(nums)
        nums.sort()
        ans = []

        for i in range(n - 2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            l, r = i + 1, n - 1
            while l < r:
                result = nums[i] + nums[l] + nums[r]
                if result > 0:
                    r -= 1
                elif result < 0:
                    l += 1
                else:
                    ans.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while nums[l] == nums[l - 1] and l < r:
                        l += 1
        
        return ans


