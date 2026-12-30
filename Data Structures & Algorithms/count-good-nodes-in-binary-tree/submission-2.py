class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        good_nodes = 0

        def good(root, largest):
            nonlocal good_nodes
            if not root:
                return

            if root.val > largest:
                largest = max(root.val, largest)
                good_nodes += 1
            elif root.val < largest:
                pass  
            else:
                good_nodes += 1

            
            good(root.left, largest)
            good(root.right, largest)

        good(root, root.val)
        return good_nodes