class Solution:
    def sumRootToLeaf(self, root: TreeNode | None) -> int:
        def dfs(node, curr):
            if node is None:
                return 0
            curr = curr * 2 + node.val                      
            if node.left is None and node.right is None:     
                return curr                                  
            return dfs(node.left, curr) + dfs(node.right, curr)  
        return dfs(root, 0)