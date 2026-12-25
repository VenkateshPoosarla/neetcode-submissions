class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        currentSum=0
        count=0
        ele_count=0
        for i in range(len(arr)):
            currentSum+=arr[i]
            ele_count +=1
            if ele_count == k:
                if currentSum/k >= threshold:
                    count += 1
                currentSum -= arr[i-k+1]
                ele_count -= 1
        return count


        