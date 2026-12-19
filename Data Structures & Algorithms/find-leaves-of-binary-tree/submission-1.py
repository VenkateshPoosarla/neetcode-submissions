# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import defaultdict
class Solution:
    def findLeaves(self, root: Optional[TreeNode]) -> List[List[int]]:
        out=defaultdict(list)
        def dfs(root):
            if not root:
                return -1
            rank=max(dfs(root.left),dfs(root.right))
            out[rank+1].append(root.val)
            return rank+1
        leaves=[]
        dfs(root)
        for i in range(len(out.keys())):
            leaves.append(out[i])
        return leaves


        