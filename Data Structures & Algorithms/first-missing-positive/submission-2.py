class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        left, mid, right = 0, 0, len(nums) - 1

        while left <= right:
            if nums[left] <= 0:
                left += 1
            elif nums[right] > 0:
                right -= 1
            else:
                nums[left], nums[right] = nums[right], nums[left]
                left += 1
                right -= 1


        i = left
        while i < len(nums):            
            target_index = nums[i] - 1 + left

            if target_index >= len(nums) or target_index < left:
                nums[i] = 0
                i += 1
                continue

            if nums[target_index] != nums[i]:
                nums[target_index], nums[i] = nums[i], nums[target_index]
            else:
                i += 1

        print(nums)
        i = left

        if i >= len(nums):
            return 1
    
        while i < len(nums):
            print("i, left, nums[i] - 1, i - left, i + 1 - left", i, left, nums[i] - 1, i - left, i + 1 - left)
            if nums[i] - 1 != i - left:
                return i + 1 - left
            i += 1

 
        return nums[-1] + 1

            


        

