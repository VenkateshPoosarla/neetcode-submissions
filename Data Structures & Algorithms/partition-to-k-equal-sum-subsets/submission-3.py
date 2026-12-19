class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        total_sum=sum(nums)
        target_sum=total_sum//k
        if not total_sum%k==0:
            return False
        nums.sort(reverse=True)
        used=[False]*len(nums)
        def backTrack(idx,subetSum,k1):
            if k1==0 :
                return True
            if subetSum==target_sum:
                return backTrack(0,0,k1-1)
            for i in range(idx,len(nums)):
                if used[i] or subetSum+nums[i]>target_sum:
                    continue
                used[i]=True    
                if backTrack(i+1,subetSum+nums[i],k1):
                    return True
                used[i]=False
            return False
        return  backTrack(0,0,k)
            



        