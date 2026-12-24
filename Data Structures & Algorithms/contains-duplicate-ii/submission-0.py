from collections import defaultdict
class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        temp_dict=defaultdict(int)
        for i in range(len(nums)):
            temp_dict[nums[i]] += 1
            if temp_dict[nums[i]]==2:
                    return True
            if i>=k:
                temp_dict[nums[i-k]] -= 1
            

        return False




        