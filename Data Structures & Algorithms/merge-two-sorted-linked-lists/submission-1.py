# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        tail = dummy

        while list1 or list2:
            if not list1:
                tail.next = list2
                break
            if not list2:
                tail.next = list1
                break

            if list1.val <= list2.val:
                tail.next = list1
                tail = tail.next
                list1 = list1.next
            else:
                tail.next = list2
                tail = tail.next
                list2 = list2.next

        return dummy.next


'''
1 -> 2 -> 4
1 -> 3 -> 5

dummy = Node()
tail = dummy 

list 1 = 1
list 2 = 1

tail.next = 1
tail = list1 (1)
tail 

'''