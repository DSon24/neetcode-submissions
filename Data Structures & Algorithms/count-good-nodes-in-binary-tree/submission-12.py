# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        good = 0
        def bfs(root,highest):
            if not root:
                return None
            nonlocal good
            if highest <= root.val:
                good += 1
            highest = max(highest,root.val)
            bfs(root.left,highest)
            bfs(root.right,highest)
        bfs(root,root.val)
        return good