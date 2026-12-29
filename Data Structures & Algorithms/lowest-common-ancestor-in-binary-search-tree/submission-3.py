# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        path = []
        res = []

        def dfs(node):
            if not node:
                return

            path.append(node)

            if node.val == p.val or node.val == q.val:
                res.append(path[:])

            dfs(node.left)
            dfs(node.right)
            path.pop()
        dfs(root)

        i = 0
        target_node = None
        while i < len(res[0]) and i < len(res[1]):
            if res[0][i].val == res[1][i].val:
                target_node = res[0][i]
            i += 1

        return target_node

'''
path to X node
path to Y node
get common element lowest
[[1, 2, 3, 5, 10], [2, 4, 5, 0]]

3 5
4 3 5


2 8 7 6 1 2 3 5 
3 99 88 99 1 2 88 8


'''