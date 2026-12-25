class Solution:
    def minDiffInBST(self, root):
        prev = None
        min_d = float('inf')
        def inorder(node):
            nonlocal prev, min_d
            if node is None:
                return
            inorder(node.left)
            if prev is not None:
                min_d = min(min_d, node.val - prev)
            prev = node.val
            inorder(node.right)
        inorder(root)
        return min_d