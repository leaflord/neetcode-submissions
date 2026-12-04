# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


def dia(root):
    maxdia = 0
    def dfs(root):
        nonlocal maxdia
        if not root: return 0
        l = dfs(root.left)
        r = dfs(root.right)
        maxdia = max(l+r, maxdia)
        return 1 + max(l, r)
    dfs(root)
    return maxdia

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        return dia(root)