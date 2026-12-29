# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        def dfs(node_p, node_q):
            if not node_p and not node_q:
                return True

            return node_p and node_q and node_p.val == node_q.val and dfs(node_p.left, node_q.left) and dfs(node_p.right, node_q.right)
        
        return bool(dfs(p, q))
