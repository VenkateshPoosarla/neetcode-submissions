# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSymmetric(self, root: Optional[TreeNode]) -> bool:
        self.has_symmetry=True
        def dfs(root1,root2):
            if root1 is None :
                if  root2 is not None:
                    self.has_symmetry=False
                return 
            if root2 is None :
                if  root1 is not None:
                    self.has_symmetry=False
                return
            if root1.val!=root2.val:
                self.has_symmetry=False
                return 
            dfs(root1.left,root2.right)     
            dfs(root1.right,root2.left)     
        dfs(root,root)
        return self.has_symmetry



            