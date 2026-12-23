class NestedIterator:
    def __init__(self, nestedList: List[NestedInteger]):
        self.idx=0
        self.arr=[]
        self.dfs(nestedList)

    def next(self) -> int:
        if self.hasNext():
            current=self.arr[self.idx]
            self.idx+=1
        return current
        
    def hasNext(self) -> bool:
        return self.idx!=len(self.arr)
    
    def dfs(self,nestedList):
        for entry in nestedList:
            if entry.isInteger():
                self.arr.append(entry.getInteger())
            else:
                self.dfs(entry.getList())
        
