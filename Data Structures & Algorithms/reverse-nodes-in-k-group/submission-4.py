# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

def list_len(head):
    answer = 0
    while head:
        answer += 1
        head = head.next
    return answer

def reverse_k(head, k):
    tail = current = head
    previous = None
    for _ in range(k):
        tmp = current.next 
        current.next = previous
        previous = current
        current = tmp
    return previous, tail, current

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        n = list_len(head)
        if n == 1:
            return head
        sections = []
        current = head
        for _ in range(n // k):
            new_head, new_tail, current = reverse_k(current, k)
            sections.append((new_head, new_tail))
        if current:
            sections.append((current, None))
        for i in range(len(sections) - 1):
            sections[i][1].next = sections[i + 1][0]
        return sections[0][0]
