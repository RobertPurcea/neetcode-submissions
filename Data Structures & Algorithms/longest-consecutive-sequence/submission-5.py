class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = list(set(nums))
        nums.sort()
        

        print(nums)
        if not nums:
            return 0

        m = 1
        prev_value = float('-inf')
        curr_max = 1
        for i in range(len(nums)):
            if nums[i] == prev_value + 1:
                curr_max += 1
            else:
                m = max(m, curr_max)
                curr_max = 1
            
            m = max(m, curr_max)
            prev_value = nums[i]

        return m
        


