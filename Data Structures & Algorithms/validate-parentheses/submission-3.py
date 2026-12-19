class Solution:
    def isValid(self, s: str) -> bool:
        helper=[]
        if len(s) %2 ==1:
            return False
        for ch in s:
            if ch in ["}",")","]"]:
                if len(helper)>0 and helper.pop() == ch:
                    continue
                else:
                    return False
            else:
                if ch=="{":
                    helper.append("}")
                elif ch=="[":
                    helper.append("]")
                elif ch=="(":
                    helper.append(")")
                else:
                    return False
        return not len(helper)>0