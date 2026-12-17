# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# A -> B -> C -> D -> E
# STATE
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = head
        saved = None

        while curr:
            nxt = curr.next
            curr.next = saved
            saved = curr
            curr = nxt

        return saved

