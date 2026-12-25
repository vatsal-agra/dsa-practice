# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minDiffInBST(self, root: TreeNode | None) -> int:
        value = []
        def inorder(node):
            if node is None:
                return 0
            inorder(node.left)
            value.append(node.val)
            inorder(node.right)
        inorder(root)
        min_d = 1000000
        for i in range(len(value)-1,0,-1):
            if value[i] - value[i-1] < min_d:
                min_d = value[i] - value[i-1]

        return min_d