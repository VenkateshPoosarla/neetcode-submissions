# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        # Base case: if we hit null, or found either p or q, stop and return this node
        if root is None or root is p or root is q:
            return root

        # Recursively search the left and right subtrees for p and q
        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)

        # If both sides returned a node, p and q are in different subtrees -> root is the LCA
        if left and right:
            return root

        # Otherwise, bubble up whichever side found a target (or None if neither did)
        return left or right