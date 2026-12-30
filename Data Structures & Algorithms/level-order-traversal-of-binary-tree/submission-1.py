# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []

        queue = deque([root])
        res = [[root.val]]

        to_process = 1
        while len(queue) > 0:
            node = queue.popleft()
            to_process -= 1

            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

            if to_process == 0 and len(queue) > 0:
                res.append(node.val for node in list(queue))
                to_process = len(queue)

        return res

'''
[2, 3, 4, 5, 6, children...]
[1]
[] process 1
[2, 3]
[3] process 2
[3, 4, 5]
[4, 5] process 3
[4, 5, 6, 7]

'''