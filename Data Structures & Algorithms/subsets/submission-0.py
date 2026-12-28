class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res: List[List[int]] = []

        def dfs(start_index: int, curr_path:List[int]):
            res.append(curr_path[:])

            for i, curr_num in enumerate(nums[start_index:]):
                curr_path.append(curr_num)
                dfs(i + 1 + start_index, curr_path)
                curr_path.pop()

        dfs(0, [])

        return res
