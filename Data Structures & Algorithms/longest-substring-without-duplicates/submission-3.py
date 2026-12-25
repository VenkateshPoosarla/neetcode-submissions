from collections import defaultdict
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        temp=defaultdict(int)
        l=0
        maxSub=min(1,len(s))

        for r in range(len(s)):
            ch=s[r]
            temp[ch] += 1
            while temp[ch] ==2 :
                temp[s[l]] -= 1
                l+=1
            maxSub=max(maxSub,r-l+1)
        return maxSub
