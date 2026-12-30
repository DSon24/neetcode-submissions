# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        good_root = 0

        def dfs(root, highest):
            nonlocal good_root

            if not root:
                return

            if root.val >= highest:
                good_root += 1

            highest = max(root.val, highest)

            dfs(root.left, highest)
            dfs(root.right, highest)

        dfs(root, root.val)
        return good_root
