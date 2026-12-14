# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        stack = [(root,1)]
        max_heights = 0

        while stack:
            node,height = stack.pop()

            max_heights = max(height, max_heights)

            if node.left:
                stack.append([node.left, 1 + height])
            if node.right:
                stack.append([node.right, 1 + height])
        return max_heights


        