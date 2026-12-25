class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        l=0
        for r in range(1,len(nums)):
            if nums[l]==nums[r]:
                continue
            else:
                l=l+1
                nums[l],nums[r]=nums[r],nums[l]
                
            # while nums[l]==nums[r]:
            #     r=r+1
            #     if r==len(nums):
            #         break
            # l=l+1
            # r=r+1
            # nums[l],nums[r]=nums[r],nums[l]
        return l+1




        