class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        return self.longestCommonSubSequnce(s,s[::-1])
    
    def longestCommonSubSequnce(self,s,t):
        n=len(s)+1
        dp=[[0]*n for i in range(n)]
        for i in range(1,n):
            for j in range(1,n):
                if s[i-1]==t[j-1]:
                    dp[i][j]=1+dp[i-1][j-1]
                else: 
                    dp[i][j]=max(dp[i - 1][j], dp[i][j - 1])
        return dp[n-1][n-1]

        
        