class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        dd=defaultdict(int)
        for i in range(len(nums)):
            dd[nums[i]]+=1
            if dd[nums[i]]==2 :
                return nums[i]
        