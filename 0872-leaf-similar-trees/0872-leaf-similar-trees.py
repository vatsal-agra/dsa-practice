# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def leafSimilar(self, root1: TreeNode | None, root2: TreeNode | None) -> bool:
        def dfs(node,check):
            if node is None:
                return 0
            if node.left is None and node.right is None:
                check.append(node.val)
            dfs(node.left,check)
            dfs(node.right,check)
        l1 = []
        l2 = []
        a1 = dfs(root1,l1)
        a2 = dfs(root2,l2)
        return l1 == l2