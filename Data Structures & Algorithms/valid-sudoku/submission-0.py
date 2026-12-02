class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        vals_row = []
        vals_col = []
 
        for row in range(len(board)):
            for col in range(len(board)):
                if board[row][col] != ".":
                    if board[row][col] in vals_row:
                        return False

                    vals_row.append(board[row][col])

                if board[col][row] != ".":
                    if board[col][row] in vals_col:
                        return False
                    vals_col.append(board[col][row])

                
            vals_row.clear()
            vals_col.clear()

        for br in range(len(board)//3):
            for bc in  range(len(board)//3):
                one_box = []

                for i in range(3):
                    for j in range(3):
                        row_i = br*3 + i
                        col_j = bc*3 + j

                        if board[row_i][col_j] != ".":
                            if board[row_i][col_j] in one_box:
                                return False
                            one_box.append(board[row_i][col_j])

                
        return True



        