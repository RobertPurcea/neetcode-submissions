"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        dummy = Node(0)

        tail = dummy
        curr = head

        old_to_new_map = {}

        while curr:
            tail.next = Node(curr.val)

            old_to_new_map[curr] = tail.next

            tail = tail.next 
            curr = curr.next

        curr = head
        while curr:
            if curr.random:
                old_to_new_map[curr].random = old_to_new_map[curr.random]
            else:
                old_to_new_map[curr].random = None 
            curr = curr.next

        return dummy.next

        
