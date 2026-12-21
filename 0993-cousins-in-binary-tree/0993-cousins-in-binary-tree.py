class Solution:
    def isCousins(self, root, x, y):
        info = {} 
        
        def dfs(node, parent, depth):
            if node is None:
                return
            if node.val == x or node.val == y:
                info[node.val] = (depth, parent)
            dfs(node.left, node, depth+1)        
            dfs(node.right, node, depth+1)
        
        dfs(root, None, 0)                    
        
        x_depth, x_parent = info[x]
        y_depth, y_parent = info[y]

        return x_depth == y_depth and x_parent != y_parent