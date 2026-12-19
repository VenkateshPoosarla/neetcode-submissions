class Solution:
    
    def myPow(self, x: float, n: int) -> float:
        if n==0:
            return 1
        result=0

        
        if n<0:
            result=1/self.myPow(x,-n)
        
        else:
            if n%2==0:
                out=self.myPow(x,n/2)
                result=out*out
            else: 
                out=self.myPow(x,n//2)
                result=x*out*out
        return result
    
        