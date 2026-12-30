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

            steps += 1
            sol_middle = None
            if steps == k:
                sol_middle = node.val

            steps, sol_right = dfs(node.right, steps)

            sol = None
            if sol_left is not None:
                sol = sol_left
            if sol_middle is not None:
                sol = sol_middle
            if sol_right is not None:
                sol = sol_right
            return (steps, sol)

        _, sol = dfs(root, 0)

        return sol
