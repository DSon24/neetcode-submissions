# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        good_node = 0

        def goodn(root,max_value):
            if not root:
                return 
            nonlocal good_node
            
            if max_value <= root.val:
                good_node += 1
                max_value = max(root.val,max_value)
            goodn(root.left,max_value)
            goodn(root.right,max_value)
        
        goodn(root,root.val)
        return good_node

