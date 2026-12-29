class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        # Base case: empty subtree or key not found
        if not root:
            return root

        # Search left or right according to BST ordering, reassigning updated subtrees
        if root.val > key:
            root.left = self.deleteNode(root.left, key)
        elif root.val < key:
            root.right = self.deleteNode(root.right, key)
        else:
            # Node to delete found: handle 0 or 1 child cases directly
            if not root.left:
                return root.right
            if not root.right:
                return root.left

            # Two children: find the in-order successor (smallest node in right subtree)
            curr = root.right
            while curr.left:
                curr = curr.left

            # Replace current node's value with successor's value, then delete duplicate successor
            root.val = curr.val
            root.right = self.deleteNode(root.right, curr.val)

        return root