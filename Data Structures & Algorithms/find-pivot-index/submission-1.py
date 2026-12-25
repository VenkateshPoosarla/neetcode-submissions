class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        total=0
        n=len(nums)
        cumSum=[0]*n
        for i in range(n):
            cumSum[i]=total+nums[i]
            total=cumSum[i]
        if total==nums[0]:
            return 0
        for i in range(1,n):
            if total==2*cumSum[i-1] + nums[i]:
                return i

        return -1 

        