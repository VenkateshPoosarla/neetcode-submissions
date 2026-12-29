class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        dirs=[(0,1),(1,0),(0,-1),(-1,0)]
        def mark(i,j):
            if i == -1 or j == -1 or i ==len(grid) or j==len(grid[0]) or grid[i][j]=="0" : 
                return
            grid[i][j]="0" 
            for x,y in dirs:
                mark(i+x,j+y)
               
        count=0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]=="1":
                    mark(i,j)
                    count +=1
        return count
        