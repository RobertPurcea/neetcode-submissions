class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        num_rows = len(matrix)
        num_cols = len(matrix[0])

        res = []

        row, col = 0, -1

        while True:
            print("beg", matrix)
            ran = False
            while col + 1 < num_cols and matrix[row][col + 1] != '-':
                res.append(matrix[row][col + 1])
                matrix[row][col + 1] = '-'
                col += 1
                ran = True

            print("right loop", matrix)
            while row + 1 < num_rows and matrix[row + 1][col] != '-':
                res.append(matrix[row + 1][col])
                matrix[row + 1][col] = '-'
                row += 1
                ran = True

            print("down loop", matrix)
            while col - 1 >= 0 and matrix[row][col - 1] != '-':
                res.append(matrix[row][col - 1])
                matrix[row][col - 1] = '-'
                col -= 1
                ran = True

            print("left loop", matrix)
            while row - 1 >= 0 and matrix[row - 1][col] != '-':
                res.append(matrix[row - 1][col])
                matrix[row - 1][col] = '-'
                row -= 1
                ran = True
            
            if not ran:
                break

        return res