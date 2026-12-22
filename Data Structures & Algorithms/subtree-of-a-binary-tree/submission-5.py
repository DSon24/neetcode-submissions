# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # [S1] ran out of places to search
        if not root:
            return False

        # [S2] does a copy of subRoot start right here?
        if self.isSameTree(root, subRoot):
            return True

        # [S3] if not, try the left side OR the right side
        return (self.isSubtree(root.left, subRoot)
                or self.isSubtree(root.right, subRoot))

    def isSameTree(self, p, q):
        # [A] both empty
        if not p and not q:
            return True

        # [B] both exist and values match
        if p and q and p.val == q.val:
            # [C] left AND right must match
            return (self.isSameTree(p.left, q.left)
                    and self.isSameTree(p.right, q.right))

        # [D] mismatch
        return False