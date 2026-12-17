class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        self.state = matrix

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        top_left = self.state[row1][col1]
        bottom_right = self.state[row2][col2]

        s = 0

        for i in range(row1, row2 + 1):
            for j in range(col1, col2 + 1):
                s += self.state[i][j]

        return s



# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)