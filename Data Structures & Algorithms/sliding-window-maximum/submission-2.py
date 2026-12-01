class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        max_heap = [] #(val, index)
        ans = []
        for i in range(len(nums)):
            heapq.heappush(max_heap, (-nums[i], i))
            if i >= k - 1:
                while max_heap[0][1] <= i - k: #out of window
                    heapq.heappop(max_heap)
                ans.append(-max_heap[0][0])
        return ans
    # O(n logn)|O(n)
