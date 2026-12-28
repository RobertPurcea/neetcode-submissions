class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        # return 1 on no positive numbers
        # if not nums:
        #     return 1
        
        i = 0
        while i < len(nums):            
            target_index = nums[i] - 1

            if target_index < 0 or target_index >= len(nums):
                i += 1
                continue

            if nums[target_index] != nums[i]:
                nums[target_index], nums[i] = nums[i], nums[target_index]
            else:
                i += 1

        i = 0
        while i < len(nums):
            if nums[i] - 1 != i:
                return i + 1
            i += 1

        return nums[-1] + 1
