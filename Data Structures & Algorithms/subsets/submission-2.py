class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        out=[]
        def backtrack(id,buffer):
            out.append(list(buffer))
            if id==len(nums):
                return
            for i in range(id,len(nums)):
                buffer.append(nums[i])
                backtrack(i+1,buffer)
                buffer.pop()
        backtrack(0,[])
        return out
