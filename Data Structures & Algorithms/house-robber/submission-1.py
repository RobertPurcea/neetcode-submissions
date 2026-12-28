from functools import cache 

class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)

        @cache
        def dfs(i: int) -> int:
            # base case
            if i < 0:
                return 0


            return max(dfs(i - 2) + nums[i], dfs(i - 1))

        return dfs(n - 1)
