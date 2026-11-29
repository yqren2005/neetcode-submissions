class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        def canSplit(largest):
            rsum = 0
            subarray = 1
            for num in nums:
                rsum += num
                if rsum > largest:
                    rsum = num
                    subarray += 1
                    if subarray > k:
                        return False
            return True

        lo, hi = max(nums), sum(nums)
        while lo < hi:
            mid = (lo + hi) // 2
            if canSplit(mid):
                hi = mid
            else:
                lo = mid + 1
        return hi
        # O(n log s)| O(1), n = len(nums), s = sum(nums)
        
