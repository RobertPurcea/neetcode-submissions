class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        step = 0
        
        while len(nums) - 1 - step >= 1:
            for i in range(len(nums) - 1 - step):
                if nums[i] > nums[i + 1]:
                    nums[i], nums[i + 1] = nums[i + 1], nums[i]

            step += 1
        
        return nums