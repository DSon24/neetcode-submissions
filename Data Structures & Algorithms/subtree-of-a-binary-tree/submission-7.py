# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def issame(p,q):
            if not p and not q:
                return True
            if p and q and p.val == q.val:
                return issame(p.left,q.left) and issame(p.right,q.right)
            else:
                return False
        

        def search(root,subroot):
            if not root:
                return False
            if not subroot:
                return True
            if issame(root,subroot):
                return True
            return search(root.left,subroot) or search(root.right,subroot)
        return search(root,subRoot)