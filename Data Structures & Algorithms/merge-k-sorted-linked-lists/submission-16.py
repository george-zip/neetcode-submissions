import heapq

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        heap = []
        count = 0
        for current in lists:
            while current:
                heapq.heappush(heap, (current.val, count, current))
                count += 1
                current = current.next
        current = head = ListNode()
        while heap:
            _, _, node = heapq.heappop(heap)
            current.next = node
            current = current.next
        current.next = None
        return head.next