class MedianFinder:

    def __init__(self):
        self.small = [] #max_heap for lower half
        self.large = [] #min_heap for upper half


    def addNum(self, num: int) -> None:
        if self.large and self.large[0] < num:
            heapq.heappush(self.large, num)
        else:
            heapq.heappush(self.small, -num)
        #rebalance
        while len(self.small) - len(self.large) > 1:
            item = heapq.heappop(self.small)
            heapq.heappush(self.large, -item)
        while len(self.small) - len(self.large) < -1:
            item = heapq.heappop(self.large)
            heapq.heappush(self.small, -item)
        

    def findMedian(self) -> float:
        if len(self.small) - len(self.large) == 1:
            return -self.small[0]
        if len(self.small) - len(self.large) == -1:
            return self.large[0]
        return (self.large[0] - self.small[0]) / 2
        
        
        