# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        res = []
        def inorder(nodes):
            if not nodes:
                return
            inorder(nodes.left)
            res.append(nodes.val)
            inorder(nodes.right)
        inorder(root)
        return res
