# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        res = -1

        def dfs(node, steps):
            nonlocal res
            if node is None:
                return steps
            
            steps = dfs(node.left, steps)

            steps += 1
            if steps == k:
                res = node.val

            return dfs(node.right, steps)

        dfs(root, 0)

        return res 
