class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        used_indexes = set()

        def dfs(used_indexes: Set[int], curr_sol: List[int]):
            if len(curr_sol) == len(nums):
                res.append(curr_sol)

            for i in range(len(nums)):
                if i in used_indexes:
                    continue

                used_indexes.add(i)
                curr_sol.append(nums[i])

                dfs(used_indexes.copy(), curr_sol[:])

                used_indexes.remove(i)
                curr_sol.pop()


        dfs(used_indexes, [])

        return res