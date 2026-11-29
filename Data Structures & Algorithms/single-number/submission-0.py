class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        ans = 0
        for num in nums: #XOR: a^a = 0 and a^0 = a
            ans = ans ^ num
        return ans
    # O(n)|O(1)
    