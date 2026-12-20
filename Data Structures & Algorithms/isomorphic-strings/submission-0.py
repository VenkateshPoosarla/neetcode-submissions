class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        n=len(s)
        out={}
        out1={}
        for i in range(n):
            if s[i] not in out:
                out[s[i]]=t[i]
            else:
                if out[s[i]]!=t[i]:
                    return False
            if t[i] not in out1:
                out1[t[i]]=s[i]
            else:
                if out1[t[i]]!=s[i]:
                    return False
        return True

        