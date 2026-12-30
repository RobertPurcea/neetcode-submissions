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

            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

            to_process -= 1
            if to_process == 0 and len(queue):
                res.append(n.val for n in list(queue))
                to_process = len(queue)
        
        return res

