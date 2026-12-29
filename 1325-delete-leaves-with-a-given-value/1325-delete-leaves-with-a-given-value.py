class Solution:
    def removeLeafNodes(self, root: TreeNode | None, target: int) -> TreeNode | None:
        def dfs(node):
            if node is None:
                return None
            node.left = dfs(node.left)      
            node.right = dfs(node.right)
            if node.val == target and node.left is None and node.right is None:
                return None                  
            return node                      
        return dfs(root)