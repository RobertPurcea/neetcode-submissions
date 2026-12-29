# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        def dfs(node):
            if not node:
                return (-1, 0)

            depth_left, diameter_left = dfs(node.left)
            depth_right, diameter_right = dfs(node.right)

            return (max(depth_left,depth_right) + 1, max(diameter_left, diameter_right, depth_left + depth_right + 2))

        depth, diameter = dfs(root)
        
        return diameter
