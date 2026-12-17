class Solution:
    def sortColors(self, nums: List[int]) -> None:
        n = len(nums)
        """
        Do not return anything, modify nums in-place instead.
        """
        l = 0
        r = n - 1
        i = 0
        while i <= r:
            if nums[i] == 1:
                i += 1
                continue 
            
            if nums[i] == 0:
                nums[l], nums[i] = nums[i], nums[l]
                l += 1
                i += 1
                continue
            
            if nums[i] == 2:
                print(r, i, nums[r], nums[i])
                nums[r], nums[i] = nums[i], nums[r]
                print(r, i, nums[r], nums[i])
                r -= 1

            