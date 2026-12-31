# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        max_dia = 0
        def dia(root):

            nonlocal max_dia
            if not root:
                return 0
            leftt = dia(root.left)
            rightt = dia(root.right)

            max_dia = max(max_dia, leftt + rightt)


            return max(leftt,rightt) + 1
        dia(root)
        return max_dia