import heapq
class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        out=[]
        for i in range(len(arr)):
            out.append((abs(arr[i]-x),arr[i]))
        heapq.heapify(out)
        out1=[x[1] for x in heapq.nsmallest(k,out)]
        out1.sort()
        return out1
