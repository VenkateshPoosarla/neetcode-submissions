class Solution:
    def minCost(self, costs: List[List[int]]) -> int:
        n=len(costs)
        total=[[0,0,0] for i in range(n)]
        total[0]=costs[0]
        for i in range(1,n):
            total[i][0]=min(total[i-1][1],total[i-1][2])+costs[i][0]
            total[i][1]=min(total[i-1][0],total[i-1][2])+costs[i][1]
            total[i][2]=min(total[i-1][1],total[i-1][0])+costs[i][2]
        return min(total[-1])

        