class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        i, j = 0, 0 #j tracks val
        while i < len(nums):
            if nums[i] != val:
                if i != j:
                    nums[i], nums[j] = nums[j], nums[i]
                j += 1
            i += 1
        return j
