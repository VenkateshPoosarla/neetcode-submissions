class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        def isValidRowEntry(row,col):
            for i in range(9):
                if i!=row and board[i][col]==board[row][col]:
                    return False
            return True

        def isValidColEntry(row,col):
            for i in range(9):
                if i!=col and board[row][i]==board[row][col]:
                    return False
            return True

        def isValidInBlock(row,col):
            block_row=row//3 * 3
            block_col=col//3 * 3
            for i in range(3):
                for j in range(3):
                    r, c = block_row + i, block_col + j
                    if  r !=row and c !=col and board[r][c]==board[row][col]:
                        return False
            return True

        for i in range(9):
            for j in range(9):
                if board[i][j]=="." or (isValidRowEntry(i,j) and isValidColEntry(i,j) and isValidInBlock(i,j) ):
                    continue
                else:
                    return False

        return True
                
                
             