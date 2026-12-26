class Solution:
    def findMode(self, root: TreeNode | None) -> list[int]:
        found = {}
        def dfs(node):
            if node is None:
                return
            found[node.val] = found.get(node.val, 0) + 1   
            dfs(node.left)
            dfs(node.right)
        dfs(root)
        best = max(found.values())                          
        return [k for k, c in found.items() if c == best]   