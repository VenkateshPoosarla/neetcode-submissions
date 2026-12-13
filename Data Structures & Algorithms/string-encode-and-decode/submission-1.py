class Solution:

    def encode(self, strs: List[str]) -> str:
        out=""
        for word in strs:
            out=out+str(len(word))+":" + word
        return out 

    def decode(self, s: str) -> List[str]:
        out=[]
        start=0
        while start<len(s):
            temp=s.index(":",start)
            size=int(s[start:temp])
            word_start=temp+1
            word_end=word_start+size
            word=s[word_start:word_end]
            out.append(word)
            start=word_end
        return out 
