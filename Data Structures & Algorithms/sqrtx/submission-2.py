class Solution:
    def mySqrt(self, x: int) -> int:
        if x<2:
            return x
        out=x
        for i in range(1,x):
            if i*i>x:
                break
            out=i

        return out
        