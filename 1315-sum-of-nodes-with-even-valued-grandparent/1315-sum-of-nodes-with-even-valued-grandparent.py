# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumEvenGrandparent(self, root: TreeNode | None) -> int:
        def dfs(node, parent_val, grand_val):
            if node is None:
                return 0
            mine = node.val if grand_val % 2 == 0 else 0
            return mine + dfs(node.left, node.val, parent_val) + dfs(node.right, node.val, parent_val)
        return dfs(root, 1, 1)