from collections import defaultdict
class Solution:
    def findRepeatedDnaSequences(self, s: str) -> List[str]:
        temp=defaultdict(int)
        out=set()
        for i in range(len(s)-9):
            substr=s[i:i+10]
            temp[substr]+=1
            if temp[substr]>1:
                out.add(substr)
        return list(out)
        




        
