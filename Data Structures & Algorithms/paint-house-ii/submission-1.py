class Solution:
    def minCostII(self, costs: List[List[int]]) -> int:
        n=len(costs)
        k=len(costs[0])
        total_cost=[[0]*k for i in range(n)]
        total_cost[0]=costs[0][:]
        
        for i in range(1,n):
            prev=total_cost[i-1]
            for j in range(k):
                block1=min(prev[0:j]) if j!=0 else float("inf")
                block2=min(prev[j+1:]) if j!=k-1 else float("inf")
                total_cost[i][j]=costs[i][j]+min(block1,block2)
        return min(total_cost[n-1])

        