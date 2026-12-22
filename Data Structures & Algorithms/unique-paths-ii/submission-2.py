class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        m=len(obstacleGrid)
        n=len(obstacleGrid[0])
        board=[[0]*n for i in range(m)]
        for i in range(m):
            up=0
            right=0
            for j in range(n): 
                if i==0 and j==0 and obstacleGrid[0][0]!=1 :
                    board[0][0]=1
                    continue
                if obstacleGrid[i][j]==1:
                    board[i][j]=0
                    continue

                up= board[i-1][j] if i-1>=0 else 0
                right=board[i][j-1] if j-1>=0 else 0   
                board[i][j]=up+right
        return board[m-1][n-1]
                

                 
        