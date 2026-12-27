# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        diff = 0
        def height(root):
            if not root:
                return False
            left = height(root.left)
            right = height(root.right)

            nonlocal diff

            diff = max(diff,abs(left - right))

            return max(left,right) + 1
        height(root)
        return diff <= 1

