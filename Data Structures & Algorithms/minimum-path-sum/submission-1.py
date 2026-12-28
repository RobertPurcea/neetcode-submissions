from functools import cache

class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])

        @cache
        def dfs(r: int, c: int) -> int:
            if r >= m or c >= n:
                return float('inf')
            
            if r == m - 1 and c == n - 1:
                return grid[r][c]

            return grid[r][c] + min(dfs(r + 1, c), dfs(r, c + 1))

        return dfs(0, 0)
