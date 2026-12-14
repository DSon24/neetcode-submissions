# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:

        def maximum(node):
            if not node:
                return 0
            
            leftt = maximum(node.left)
            rightt = maximum (node.right)
            return 1 + max(leftt,rightt)
        return maximum(root)


        