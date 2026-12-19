from collections import Counter,defaultdict
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        counter=Counter(t)
        need=len(counter)
        l=0
        have=0
        shortest_str=s
        temp=defaultdict(int)
        res=[-1,-1]
        best_len=len(s)+1
        for r in range(len(s)):
            ch=s[r]
            temp[ch]+=1
            if ch in counter and temp[ch] == counter[ch]:
                have+=1
            while have==need:
                if r-l+1 < best_len:
                    best_len=r-l+1
                    res=[l,r]
                ch1=s[l]
                temp[ch1] -= 1
                if ch1 in counter and temp[ch1] < counter[ch1]:
                    have-=1
                l+=1
        return s[res[0]:res[1]+1] if best_len != float("inf") else ""
                






        