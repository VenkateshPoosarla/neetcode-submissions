class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        subSum=0
        maxSubSum=float("-inf")
        for i in range(len(nums)):
            subSum=max(nums[i],subSum+nums[i])
            maxSubSum=max(maxSubSum,subSum)
           
        return  maxSubSum   

        