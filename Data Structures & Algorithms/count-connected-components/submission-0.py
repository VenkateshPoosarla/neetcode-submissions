class UnionFind:
        def __init__(self,n):
            self.parent=[i for i in  range(n)]
            self.rank=[0]*n
            self.comps=n

        def find(self,x):
            if x!=self.parent[x]:
                self.parent[x]=self.find(self.parent[x])
            return self.parent[x]
        
        def union(self,x,y):
            parX=self.find(x)
            parY=self.find(y)
            if parX==parY:
                return False
                
            if self.rank[parX] < self.rank[parY]:
                self.parent[parX] = parY
            elif self.rank[parX] > self.rank[parY]:
                self.parent[parY] = parX
            else:
                self.parent[parY] = parX
                self.rank[parX] += 1  
            
            self.comps -=1

class Solution:

    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        uf=UnionFind(n)
        for edge in edges:
            uf.union(edge[0],edge[1])
        return uf.comps
        

        