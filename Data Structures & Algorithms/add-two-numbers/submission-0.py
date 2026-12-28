# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        l1_reversed = l1
        l2_reversed = l2

        dummy = tail = ListNode(0)
        rest = 0
        while l1_reversed and l2_reversed:
            s = l1_reversed.val + l2_reversed.val + rest
            rest = s // 10
            digit = s % 10

            tail.next = ListNode(digit)
            tail = tail.next
            l1_reversed = l1_reversed.next
            l2_reversed = l2_reversed.next

        while l1_reversed:
            s = l1_reversed.val + rest
            rest = s // 10
            digit = s % 10

            tail.next = ListNode(digit)
            tail = tail.next
            l1_reversed = l1_reversed.next

        while l2_reversed:
            s = l2_reversed.val + rest
            rest = s // 10
            digit = s % 10

            tail.next = ListNode(digit)
            tail = tail.next
            l2_reversed = l2_reversed.next

        if rest != 0:
            tail.next =  ListNode(rest)
            rest = 0

        return dummy.next



'''
98312
78654

12176

16


'''
        