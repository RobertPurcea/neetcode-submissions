class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []

        candidates.sort()
        print(candidates)

        def dfs(start_index: int, curr_sum: int, curr_path: List[int]):
            if curr_sum > target:
                return

            if curr_sum == target:
                return res.append(curr_path[:])

            prev_num = None
            for i in range(start_index, len(candidates)):
                if candidates[i] == prev_num:
                    continue
                prev_num = candidates[i]
                curr_path.append(candidates[i])
                dfs(i + 1, curr_sum + candidates[i], curr_path)
                curr_path.pop()

        dfs(0, 0, [])

        return res
