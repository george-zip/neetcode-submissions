# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

def list_len(head):
    result = 0
    while head:
        result += 1
        head = head.next
    return result

def reverse_k(head, k):
    # reverse k nodes and return new head, tail, and next node
    tail = current = head
    previous = None
    for _ in range(k):
        tmp = current.next
        current.next = previous
        previous = current
        current = tmp
        if not current:
            break
    return previous, tail, current

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        n = list_len(head)
        if n == 1:
            return head
        groups = []
        current = head
        for _ in range(n // k):
            head, tail, current = reverse_k(current, k)
            groups.append((head, tail))
        if current:
            groups.append((current, None))
        new_head = groups[0][0]
        for i in range(len(groups) - 1):
            groups[i][1].next = groups[i + 1][0]
        return new_head