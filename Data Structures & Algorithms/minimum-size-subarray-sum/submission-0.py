class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        l,r=0,0
        currentSum=0
        minSub=len(nums)+1
        for r in range(len(nums)):
            currentSum += nums[r]
            while currentSum >= target:
                currentSum -= nums[l]
                subSize=r-l+1
                minSub=min(minSub,subSize)
                l += 1
                
        return minSub if minSub!=len(nums)+1 else 0

                
        