class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        for i in range(9):
            row = set()
            for col in range(9):
                if board[i][col] == ".":
                    continue
                elif board[i][col] in row:
                    return False
                else:
                    row.add(board[i][col])


        
        for col in range(9):
            col_set = set()
            for i in range(9):
                if board[i][col] == ".":
                    continue
                elif board[i][col] in col_set:
                    return False
                else:
                    col_set.add(board[i][col])

        for square in range(9):
            square_set = set()
            for row in range(3):
                for col in range(3):
                    roww = (square // 3)*3 + row
                    coll = (square % 3)*3 + col

                    if board[roww][coll] == ".":
                        continue
                    elif board[roww][coll] in square_set:
                        return False
                    else:
                        square_set.add(board[roww][coll])
        return True

