class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        def dfs(start_index: int, curr_sum: int, curr_path: List[int]):
            if curr_sum > target:
                return
            
            if curr_sum == target:
                return res.append(curr_path[:])

            for i in range(start_index, len(nums)):
                curr_path.append(nums[i])
                dfs(i, curr_sum + nums[i], curr_path)
                curr_path.pop()

        dfs(0, 0, [])

        return res
