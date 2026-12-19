class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        t_sum = sum(nums)
        if t_sum % k != 0:
            return False

        p_sum = t_sum // k
        used = [False] * len(nums)
        nums.sort(reverse=True)

        def backTrack(idx: int, subsetSum: int, k1: int) -> bool:
            if k1 == 0:
                return True
            if subsetSum == p_sum:
                return backTrack(0, 0, k1 - 1)

            for j in range(idx, len(nums)):
                if used[j] or nums[j] + subsetSum > p_sum:
                    continue
                # Skip duplicate values at the same recursion level to avoid TLE
                if j > idx and nums[j] == nums[j - 1] and not used[j - 1]:
                    continue

                used[j] = True
                if backTrack(j + 1, nums[j] + subsetSum, k1):
                    return True
                used[j] = False

                # If picking the first available element in an empty subset fails, no need to continue
                if subsetSum == 0:
                    return False

            return False

        return backTrack(0, 0, k)

        