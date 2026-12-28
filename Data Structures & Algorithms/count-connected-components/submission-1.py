class UnionFind:
    def __init__(self,n):
        self.parent=list(range(n))
        self.rank=[0]*n
        self.comps=n
    def find(self,x):
        if x!=self.parent[x]:
            y=self.find(self.parent[x])
            self.parent[x]=y
        return self.parent[x]
    def union(self,x,y):
        parX=self.find(x)
        parY=self.find(y)
        if parX==parY:
            return False
        
        if self.rank[parX]<self.rank[parY]:
            self.parent[parX]=parY
        elif self.rank[parX]>self.rank[parY]:
            self.parent[parY]=parX
        else:
            self.parent[parY] = parX
            self.rank[parX] += 1

        self.comps-=1
        return True
class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        uf=UnionFind(n)
        for x in edges:
            uf.union(x[0],x[1])
        return uf.comps
        