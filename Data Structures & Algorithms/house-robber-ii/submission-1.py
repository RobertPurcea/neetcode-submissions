from functools import cache 

class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)

        @cache
        def dfs(i: int, circular: bool = False) -> int:
            if i < 0:
                return 0
            if i == 0 and circular:
                return 0

            if i == (n - 1):
                return max(dfs(i - 2, True) + nums[i], dfs(i - 1, circular))
            else:
                return max(dfs(i - 2, circular) + nums[i], dfs(i - 1, circular))

        return dfs(n - 1)
