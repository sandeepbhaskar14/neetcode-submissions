class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        rows = len(matrix)
        cols = len(matrix[0])

        self.prefix = [[0] * cols for i in range(rows)]

        for i in range(rows):
            for j in range(cols):
                num = matrix[i][j]
                left = self.prefix[i][j-1] if j > 0 else 0
                up = self.prefix[i-1][j] if i > 0 else 0
                diag = self.prefix[i-1][j-1] if i > 0 and j > 0 else 0
                self.prefix[i][j] = num + left + up - diag

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        res = self.prefix[row2][col2]
        res -= self.prefix[row1-1][col2] if row1 > 0 else 0
        res -= self.prefix[row2][col1-1] if col1 > 0 else 0
        res += self.prefix[row1-1][col1-1] if row1 > 0 and col1 > 0 else 0

        return res


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)