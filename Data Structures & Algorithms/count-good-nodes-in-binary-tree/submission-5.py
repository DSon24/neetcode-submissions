# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        good_root = 0
        def dfs(root,highest):
            if not root:
                return False
            nonlocal good_root
            if highest < root.val:
                highest = max(root.val,highest)
                good_root += 1
            elif highest > root.val:
                pass
            else:
                good_root += 1
            dfs(root.left,highest)
            dfs(root.right,highest)
        dfs(root,root.val)
        return good_root


