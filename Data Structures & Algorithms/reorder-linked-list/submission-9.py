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

def reverse_list(head):
    current, previous = head, None
    while current:
        tmp = current.next
        current.next = previous
        previous = current
        current = tmp
    return previous

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        n = list_len(head)
        current = head
        for _ in range(-(-n // 2)):
            current = current.next
        second_head = reverse_list(current)
        current = first_head = head
        first_head = first_head.next
        for i in range(1, n):
            if i % 2:
                current.next = second_head
                second_head = second_head.next
            else:
                current.next = first_head
                first_head = first_head.next
            current = current.next
        current.next = None
        