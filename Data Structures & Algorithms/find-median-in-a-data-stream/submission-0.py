import heapq
class MedianFinder:

    def __init__(self):
        self.large=[] # should have small values
        self.small=[] # should have large values
         

    def addNum(self, num: int) -> None:
        large=len(self.large)
        small=len(self.small)
        if (small+large)%2==0:
            heapq.heappush(self.large,num)
            out=heapq.heappop(self.large)
            heapq.heappush(self.small,-out)
        else:
            heapq.heappush(self.small,-num)
            out=-1*heapq.heappop(self.small)
            heapq.heappush(self.large,out)
 
    def findMedian(self) -> float:
        large=len(self.large)
        small=len(self.small)
        if small == large:
            return (self.large[0] - self.small[0])/2
        else:
            return  -self.small[0] 
        
        