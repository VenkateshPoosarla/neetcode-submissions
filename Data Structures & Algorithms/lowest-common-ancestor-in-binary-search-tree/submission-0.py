# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        lca=None
        low = p.val if p.val<q.val else q.val
        high = p.val if p.val>q.val else q.val
        tmp=root
        while tmp :
            if tmp.val==low or tmp.val==high or low<tmp.val<high:
                return tmp
            elif low<tmp.val and high<tmp.val: 
                tmp=tmp.left
            else:
                tmp=tmp.right
        return None

        