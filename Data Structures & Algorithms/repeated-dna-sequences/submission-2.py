from collections import defaultdict
class Solution:
    def findRepeatedDnaSequences(self, s: str) -> List[str]:
        temp=defaultdict(int)
        out=list()
        for i in range(len(s)-9):
            substr=s[i:i+10]
            temp[substr]+=1
            if temp[substr]==2:
                out.append(substr)
        return out
        




        
