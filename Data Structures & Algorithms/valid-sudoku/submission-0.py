class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row = set()
        for i in range(len(board)):
            for j in range(9):
                if board[i][j] in row:
                    return False
                elif board[i][j] == '.':
                    continue
                else:
                    row.add(board[i][j])
            row.clear()
        
        for i in range(9):
            for j in range(9):
                if board[j][i] in row:
                    return False
                elif board[j][i] == '.':
                    continue
                else:
                    row.add(board[j][i])
            row.clear()

        for row_num in range(0,9,3):
            for col_num in range(0,9,3):
                for i in range(3):
                    for j in range(3):
                        if board[row_num + i][col_num + j] in row:
                            return False
                        elif board[row_num + i][col_num + j] == '.':
                            continue
                        else:
                            row.add(board[row_num + i][col_num + j])
                row.clear()

        return True


        