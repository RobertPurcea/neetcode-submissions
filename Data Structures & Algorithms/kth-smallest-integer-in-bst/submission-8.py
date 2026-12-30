# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        sol = None
        step = 0

        def dfs(node):
            nonlocal sol, step

            if node is None or sol is not None:
                return

            dfs(node.left)

            step += 1
            if step == k:
                sol = node.val

            dfs(node.right)

        dfs(root)

        return sol
