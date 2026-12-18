from collections import Counter

class Solution:
    SUDOKU_SIZE = 9

    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows_seen = [set() for _ in range(self.SUDOKU_SIZE)]
        cols_seen = [set() for _ in range(self.SUDOKU_SIZE)]
        squares_seen = [set() for _ in range(self.SUDOKU_SIZE)]

        for ri, r in enumerate(board):
            for ci, c in enumerate(r):
                if c == '.':
                    continue

                square_index = ri // 3 * 3 + ci // 3

                print(ri, ci, square_index)
                
                # test if its seen if yes return False
                if c in rows_seen[ri] or c in cols_seen[ci] or c in squares_seen[square_index]:
                    return False

                # add to seen sets
                rows_seen[ri].add(c)
                cols_seen[ci].add(c)
                squares_seen[square_index].add(c)
        
        return True
