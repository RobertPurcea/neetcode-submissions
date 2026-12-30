# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        def dfs(node, steps):
            if node is None:
                return (steps, None)
            
            steps, sol_left = dfs(node.left, steps)
            if sol_left is not None:
                return (steps, sol_left)

            steps += 1
            if steps == k:
                return (steps, node.val)

            return dfs(node.right, steps)

        _, sol = dfs(root, 0)

        return sol
