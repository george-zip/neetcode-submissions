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
        k = len(lists)
        for i in range(k):
            if lists[i]:
                current = lists[i]
                heapq.heappush(heap, (current.val, count, current))
                count += 1
        current = head = ListNode()
        while heap:
            _, _, node = heapq.heappop(heap)
            current.next = node
            if node.next:
                next_node = node.next
                heapq.heappush(heap, (next_node.val, count, next_node))
                count += 1
            current = current.next
        current.next = None
        return head.next