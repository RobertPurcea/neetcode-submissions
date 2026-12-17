# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# A -> B -> C -> D -> E
# STATE
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr, state = head, None

        while curr:
            next_node = curr.next
            curr.next = state
            state = curr
            curr = next_node

        return state

