class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        test1={
            "2":"abc",
            "3":"def",
            "4":"ghi",
            "5":"jkl",
            "6":"mno",
            "7":"pqrs",
            "8":"tuv",
            "9":"wxyz"
        }
        out=[]
        def dfs(buffer,idx):
            if idx==len(digits):
                out.append(buffer)
                return 
            for ch in test1[digits[idx]]:
                dfs(buffer+ch,idx+1)
        if len(digits)!=0:
            dfs("",0)
        return out 
        