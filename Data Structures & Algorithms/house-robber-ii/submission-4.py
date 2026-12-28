from functools import cache 

class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)

        if n == 1:
            return nums[0]

        @cache
        def dfs(left: int, right: int) -> int:
            if right < left:
                return 0

            return max(dfs(left, right - 2) + nums[right], dfs(left, right - 1))

        first_house = dfs(0, n - 2)
        last_house = dfs(1, n - 1)

        print(first_house, last_house)

        return max(first_house, last_house)
