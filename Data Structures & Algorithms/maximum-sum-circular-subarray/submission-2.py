class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        currMin=0
        currMax=0
        globMin=float("inf")
        globMax=float("-inf")
        total=0
        for num in nums:
           currMin=min(num,currMin+num)
           globMin=min(globMin,currMin)
           currMax=max(num,currMax+num) 
           globMax=max(globMax,currMax)
           total+=num
        if globMax<0:
            return globMax
        return max(globMax,total-globMin)