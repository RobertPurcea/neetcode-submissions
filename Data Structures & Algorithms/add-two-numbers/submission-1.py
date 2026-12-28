# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = tail = ListNode(0)
        rest = 0

        while l1 or l2:
            l1_val = l1.val if l1 else 0
            l2_val = l2.val if l2 else 0

            s = l1_val + l2_val + rest
            rest = s // 10
            digit = s % 10

            tail.next = ListNode(digit)
            tail = tail.next
            l1 = l1 and l1.next
            l2 = l2 and l2.next

        if rest != 0:
            tail.next =  ListNode(rest)
            rest = 0

        return dummy.next
     