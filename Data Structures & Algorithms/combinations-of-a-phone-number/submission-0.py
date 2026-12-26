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
        out=[""]
        if len(digits)==0:
            return []
        for c1 in digits:
            test=[]
            for ch in test1[c1]:
                for comb in out:
                    test.append(comb+ch)
            out=test
        return out 