# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findDistance(self, root: TreeNode | None, p: int, q: int) -> int:
        def find_lca(node: TreeNode) -> TreeNode:
            if not node or node.val == p or node.val == q:
                return node
            
            left, right = find_lca(node.left), find_lca(node.right)

            if left and right:
                return node
            
            return left if left else right
        
        def find_dist(node: TreeNode, target: int, depth: int = 0) -> int:
            if not node:
                return -1
            
            if node.val == target:
                return depth
            
            left = find_dist(node.left, target, depth + 1)
            if left != -1:
                return left
            return find_dist(node.right, target, depth + 1)

        lca = find_lca(root)
        return find_dist(lca, p) + find_dist(lca, q)