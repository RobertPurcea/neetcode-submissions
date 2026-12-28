from functools import cache

class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        m = len(obstacleGrid)
        n = len(obstacleGrid[0])

        @cache
        def dfs(r: int, c: int) -> int:
            if r >= m or c >= n or obstacleGrid[r][c]:
                return 0
            if r == m - 1 and c == n - 1:
                return 1

            return dfs(r + 1, c) + dfs(r, c + 1)

        return dfs(0, 0)

        