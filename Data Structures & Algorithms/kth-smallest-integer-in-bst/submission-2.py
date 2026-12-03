# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right



def kth(root: Optional[TreeNode], k: int) -> int:
    data = []
    def inorder(root):
        if not root:
            return
        inorder(root.left)
        data.append(root.val)
        inorder(root.right)
    inorder(root)
    return data[k-1]

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        return kth(root, k)