class Solution:
    def rob(self, nums: List[int]) -> int:
        pp, p = 0, 0 #prev's prev, prev
        for num in nums:
            pp, p = p, max(num + pp, p)
        return p
    # O(n)|O(1)
    