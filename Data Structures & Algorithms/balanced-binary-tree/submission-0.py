# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def dfs(root, curr_depth):
            if not root:
                return (0, True)

            left, is_balanced_left = dfs(root.left, curr_depth + 1)
            right, is_balanced_right = dfs(root.right, curr_depth + 1)

            is_balanced = 0 <= abs(left - right) <= 1

            return (max(left, right) + 1, is_balanced and is_balanced_left and is_balanced_right)
        
        depth, is_balanced = dfs(root, 0)

        return is_balanced
