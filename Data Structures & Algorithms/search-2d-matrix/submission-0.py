class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # calc middle element of a matrix formula
        # the use that as pivot
        # from 0 to m * n - 1
        # 5  % row = % 4 = 1  1
        # 8  % num_col = col number
        # 8 % num_rows =  % 3 = 2 = row index

        r = len(matrix)
        c = len(matrix[0])
        left, right = 0, r * c - 1

        while left <= right:
            mid = (left + right) // 2

            mid_el = matrix[mid // c][mid % c]
            if mid_el < target:
                left = mid + 1
            elif mid_el > target:
                right = mid - 1
            else:
                return True
        
        return False
