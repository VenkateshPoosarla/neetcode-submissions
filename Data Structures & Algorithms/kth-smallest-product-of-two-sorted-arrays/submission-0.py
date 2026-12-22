class Solution:
    def kthSmallestProduct(self, nums1: List[int], nums2: List[int], k: int) -> int:
        out=[]
        for i in range(len(nums1)):
            for j in range(len(nums2)):
                out.append(nums1[i]*nums2[j])
        out.sort()
        return out[k-1]