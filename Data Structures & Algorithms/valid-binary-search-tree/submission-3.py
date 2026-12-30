# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def dfs(node, min_limit, max_limit):
            if node is None:
                return True

            curr_valid = min_limit < node.val < max_limit

            return dfs(node.left, min_limit, node.val) and dfs(node.right, node.val, max_limit) and curr_valid
        
        return dfs(root, float('-inf'), float('inf'))
