# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        dummy = ListNode(0, head)

        slow = dummy.next
        fast = dummy and dummy.next and dummy.next.next

        while fast:
            # cycle found
            if slow == fast:
                return True

            
            slow = slow.next
            if fast and fast.next:
                fast = fast.next.next
            else:
                fast = None

        
        return False
               




# 1 -> 2 
#   <-
