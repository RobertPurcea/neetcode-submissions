# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        count = 0

        def dfs(node, curr_max_val):
            nonlocal count

            if not node:
                return

            if node.val >= curr_max_val:
                count += 1
                dfs(node.left, node.val)
                dfs(node.right, node.val)
            else:
                dfs(node.left, curr_max_val)
                dfs(node.right, curr_max_val)        
        
        dfs(root, float('-inf'))

        return count
        

'''

'''