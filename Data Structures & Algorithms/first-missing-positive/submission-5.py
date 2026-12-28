class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        left, mid, right = 0, 0, len(nums) - 1

        # split array in 2 parts, first negative numbers then positive
        while left <= right:
            if nums[left] <= 0:
                left += 1
            elif nums[right] > 0:
                right -= 1
            else:
                nums[left], nums[right] = nums[right], nums[left]
                left += 1
                right -= 1

        # keep only the positive numbers
        nums = nums[left:]

        # return 1 on no positive numbers
        if not nums:
            return 1
        
        i = 0
        while i < len(nums):            
            target_index = nums[i] - 1

            if target_index >= len(nums) or target_index < 0:
                nums[i] = 0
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
