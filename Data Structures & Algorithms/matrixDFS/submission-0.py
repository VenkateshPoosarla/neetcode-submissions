class Solution:
    def countPaths(self, grid: List[List[int]]) -> int:
        self.paths=0
        dirs=[(0,1),(1,0),(0,-1),(-1,0)]
        visited=set()
        def dfs(i,j):
            if grid[i][j]==1:
                return 
            if i==len(grid)-1 and j==len(grid[0])-1 :
                self.paths +=1
                return
            for d in dirs:
                x,y=i+d[0],j+d[1]
                if (
                    x==len(grid)
                    or x<0
                    or y<0
                    or y==len(grid[0])
                    or (x,y) in visited 
                    or grid[x][y]==1):
                    continue
                point=(x,y)
                visited.add(point)
                dfs(x,y)
                visited.remove(point)
        if grid[0][0] == 0:
            visited.add((0, 0))
            dfs(0,0)

        return self.paths
                
                