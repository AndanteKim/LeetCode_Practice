# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def str2tree(self, s: str) -> Optional[TreeNode]:
        def get_num(i: int) -> (int, int):
            is_neg = False

            if s[i] == '-':
                is_neg = True
                i += 1
            num = 0

            while i < n and s[i].isdigit():
                num = num * 10 + int(s[i])
                i += 1
            
            return num if not is_neg else -num, i


        def dfs(i: int) -> (TreeNode, int):
            if i == n:
                return None, i

            val, i = get_num(i)
            node = TreeNode(val)

            if i < n and s[i] == '(':
                node.left, i = dfs(i + 1)
            
            if node.left and i < n and s[i] == '(':
                node.right, i = dfs(i + 1)

            return node, i + 1 if i < n and s[i] == ')' else i
        
        n = len(s)
        return dfs(0)[0]