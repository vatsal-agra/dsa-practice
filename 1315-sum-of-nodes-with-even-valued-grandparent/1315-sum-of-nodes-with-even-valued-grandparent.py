# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumEvenGrandparent(self, root: TreeNode | None) -> int:
        sum = 0
        def dfs(node):
            nonlocal sum
            if node is None:
                return 0
            if node.val % 2 == 0:
                if node.left:
                    if node.left.left:
                        sum += node.left.left.val
                    if node.left.right:
                        sum += node.left.right.val
                if node.right:
                    if node.right.right:
                        sum += node.right.right.val
                    if node.right.left:
                        sum += node.right.left.val
            dfs(node.right)
            dfs(node.left)
        dfs(root)
        return sum