from collections import Counter

class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = []
        curr_sol = []

        nums.sort()

        def dfs(start: int):
            res.append(curr_sol[:])

            prev = set()
            for i in range(start, len(nums)):
                if nums[i] in prev:
                    continue
                prev.add(nums[i])

                curr_sol.append(nums[i])
                dfs(i + 1)
                curr_sol.pop()

        dfs(0)

        return res


'''
[3,2,2,3,2,4]

3
    32
        322
        323
        324
    33
        332
        334
    34
2
4

for each local num[i] should not repeat
'''