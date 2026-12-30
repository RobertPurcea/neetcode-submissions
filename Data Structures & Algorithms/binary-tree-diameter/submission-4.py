# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        max_diameter = 0

        def dfs(node):
            nonlocal max_diameter

            if not node:
                return 0

            curr_depth_left = dfs(node.left) + 1
            curr_depth_right = dfs(node.right) + 1

            max_diameter = max(curr_depth_left + curr_depth_right - 2, max_diameter)

            return max(curr_depth_left, curr_depth_right)

        print(dfs(root))
        
        return max_diameter
