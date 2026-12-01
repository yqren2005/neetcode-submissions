class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        # O(n^3)
        n = len(nums)
        ans = []
        if n < 4:
            return ans
        nums.sort()

        for i in range(n - 3):
            if i > 0 and nums[i - 1] == nums[i]:
                continue
            for j in range(i + 1, n - 2):
                if j > i + 1 and nums[j - 1] == nums[j]:
                    continue
                l, r = j + 1, n - 1
                while l < r:
                    result = nums[i] + nums[j] + nums[l] + nums[r]
                    if result > target:
                        r -= 1
                    elif result < target:
                        l += 1
                    else:
                        ans.append([nums[i], nums[j], nums[l], nums[r]])
                        l += 1
                        r -= 1
                        while nums[l - 1] == nums[l] and l < r:
                            l += 1
        
        return ans

        