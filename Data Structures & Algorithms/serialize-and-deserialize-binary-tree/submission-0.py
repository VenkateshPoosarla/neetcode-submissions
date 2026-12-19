# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        out=[]
        def pre_order(node):
            if not node:
                out.append("N")
                return
            out.append(str(node.val))
            pre_order(node.left)
            pre_order(node.right)
        pre_order(root)
        return ",".join(out)


        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        vals=data.split(",")
        self.idx=0
        def dfs():
            if vals[self.idx]=="N":
                self.idx+=1
                return None
            root=TreeNode(int(vals[self.idx]))
            self.idx +=1
            root.left=dfs()
            root.right=dfs()
            return root
        return dfs()




