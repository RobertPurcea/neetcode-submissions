from collections import Counter

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for board_row_index, board_row in enumerate(board):
            for board_col_index, board_col in enumerate(board_row):
                row_el = [el for el in board_row if el != '.']
                col_el = [row[board_col_index] for row in board if row[board_col_index] != '.']

                square_el = []
                start_row = board_row_index // 3 * 3 if board_row_index != 0 else 0
                start_col = board_col_index // 3 * 3 if board_col_index != 0 else 0
                for row in range(start_row, start_row + 3):
                    for col in range(start_col, start_col +3):
                        print(row, col, board_row_index, board_col_index)
                        if board[row][col] != '.':
                            square_el.append(board[row][col])
                
                row_counter = Counter(row_el)
                col_counter = Counter(col_el)
                square_counter = Counter(square_el)

                valid_rows = len(row_counter) == len(row_el)
                valid_cols = len(col_counter) == len(col_el)
                valid_square = len(square_counter) == len(square_el)

                if not (valid_rows and valid_cols and valid_square):
                    return False

        return True


# % 3 == 0 start of row / col
# % 3 == 1 middle
# % 3 == 2 last el
# 5 % 3 == 2 therefore last row / col  
