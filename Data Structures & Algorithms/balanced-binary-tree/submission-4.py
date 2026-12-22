# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        diff = 0
        def balance(root):
            if not root:
                return 0
            
            left = balance(root.left)
            right = balance(root.right)

            nonlocal diff

            diff = max(diff, abs(left - right))

            return max(left,right) + 1
        balance(root)
        return diff <= 1 
