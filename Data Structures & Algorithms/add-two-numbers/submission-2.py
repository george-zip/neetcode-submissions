# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        current = new_head = ListNode()
        carry = 0
        while l1 and l2:
            val = l1.val + l2.val + carry
            current.next = ListNode(
                val % 10
            )
            carry = val // 10
            l1 = l1.next
            l2 = l2.next
            current = current.next
        while l1:
            val = l1.val + carry
            current.next = ListNode(
                val % 10
            )
            carry = val // 10
            l1 = l1.next
            current = current.next
        while l2:
            val = l2.val + carry
            current.next = ListNode(
                val % 10
            )
            carry = val // 10
            l2 = l2.next
            current = current.next
        if carry:
            current.next = ListNode(
                carry
            )
        return new_head.next
