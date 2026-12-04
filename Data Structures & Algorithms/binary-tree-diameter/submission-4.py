# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# cache = dict()
def ht(root):
    # nonlocal cache
    if not root: return 0
    # if root in cache: return cache[root]
    res = 1 + max(ht(root.left), ht(root.right))
    # cache[root] = res
    return res

def dia(root):
    if not root: return 0
    return max(ht(root.left) + ht(root.right),
        dia(root.left),
        dia(root.right))

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        return dia(root)