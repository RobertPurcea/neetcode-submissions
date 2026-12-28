class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        def dfs(start_index: int, curr_sum: int, curr_path: List[List[int]]):
            if curr_sum > target:
                return
            
            if curr_sum == target:
                res.append(curr_path[:])

            for i in range(len(nums)):
                if i >= start_index:
                    curr_sum += nums[i]
                    curr_path.append(nums[i])
                    dfs(i, curr_sum, curr_path)
                    curr_sum -= nums[i]
                    curr_path.pop()

        dfs(0, 0, [])

        return res



'''
same number unlimited times
sum to equal target

unique combinations

for range curr_index - end:
    curr_sum += 
'''