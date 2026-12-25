# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

from heapq import *

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # Use heap of size k, k = len(lists)
        h = []
        for i, node in enumerate(lists):
            if node:
                # include i to avoid TypeError: '<'
                heappush(h, (node.val, i, node))
        
        dummy = curr = ListNode()
        while h:
            _, i, node = heappop(h)
            if node.next:
                heappush(h, (node.next.val, i, node.next))
            curr.next = node
            curr = curr.next
        return dummy.next

        # O(n log k) | O(k), n is total nodes
        

