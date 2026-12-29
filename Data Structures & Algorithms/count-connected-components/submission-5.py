class UnionFind:
    def __init__(self,n):
        self.parent=list(range(n))
        self.rank=[0]*n
        self.comps=n
    def find(self,x):
        if x!=self.parent[x]:
            self.parent[x]=self.find(self.parent[x])
        return self.parent[x]
    def union(self,x,y):
        pX=self.find(x)
        pY=self.find(y)
        if pX==pY:
            return False
        if self.rank[pX]>self.rank[pY]:
            self.parent[pY]=self.parent[pX]
        elif self.rank[pX]<self.rank[pY]:
            self.parent[pX]=self.parent[pY]
        else:
             self.parent[pX]=self.parent[pY]
             self.rank[pY]=self.rank[pY]+1
        self.comps -=1
        return True
class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        uf=UnionFind(n)
        for edge in edges:
            uf.union(edge[0],edge[1])
        return uf.comps
        