# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findClosestLeaf(self, root: TreeNode | None, k: int) -> int:
        def preprocess(parent: TreeNode, child: TreeNode) -> None:
            nonlocal start
            if not child:
                return

            if child.val == k:
                start = child

            ancestors[child] = parent
            preprocess(child, child.left)
            preprocess(child, child.right)

        def dfs(node: TreeNode, depth: int) -> None:
            nonlocal ans, min_depth
            if not node or node in visited:
                return
            visited.add(node)
            if not (node.left or node.right):
                if depth < min_depth:
                    min_depth = depth
                    ans = node.val
                return
            
            dfs(node.left, depth + 1)
            dfs(node.right, depth + 1)
            dfs(ancestors[node], depth + 1)
        
        start, ancestors = None, dict()
        preprocess(None, root)

        ans, min_depth = -1, float('inf')
        visited = set()
        dfs(start, 0)

        return root.val if ans == -1 else ans