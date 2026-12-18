class NumMatrix:
    # up + left - corner + current
    def __init__(self, matrix: List[List[int]]):
        self.prefix = [[0] * len(matrix[0]) for _ in range(len(matrix))]
        self.matrix = matrix

        for row in range(len(matrix)):
            for col in range(len(matrix[0])):
                up = self.prefix[row-1][col] if row - 1 >= 0 else 0
                left = self.prefix[row][col-1] if col - 1 >= 0 else 0
                corner = self.prefix[row-1][col-1] if row - 1 >= 0 and col - 1 >= 0 else 0
 
                self.prefix[row][col] = up + left - corner + matrix[row][col]

    # sum(row2,col2) - sum(row1 - 1, col2) - sum(row2,col1 - 1) + sum(row1 - 1, col1 - 1)
    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        curr = self.prefix[row2][col2]
        top_right = self.prefix[row1 - 1][col2] if row1 - 1 >= 0 else 0
        bottom_left = self.prefix[row2][col1 - 1] if col1 - 1 >= 0 else 0
        corner = self.prefix[row1 - 1][col1 - 1] if row1 - 1 >= 0 and col1 - 1 >= 0 else 0

        return curr - top_right - bottom_left + corner


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)


[[1, 2, 3],
 [4, 5, 6],
]