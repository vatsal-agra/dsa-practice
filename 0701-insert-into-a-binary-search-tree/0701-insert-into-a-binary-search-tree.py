class Solution:
    def insertIntoBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        def dfs(node):
            if node is None:
                return TreeNode(val)          
            if node.val > val:
                node.left = dfs(node.left)    
            else:
                node.right = dfs(node.right)
            return node                       
        return dfs(root)