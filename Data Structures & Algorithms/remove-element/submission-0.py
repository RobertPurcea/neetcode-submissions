class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        left = 0
        not_val = 0

        for right in range(len(nums)):
            if nums[left] != val:
                left += 1
                not_val += 1
            elif nums[right] != val and nums[left] == val:
                nums[left], nums[right] = nums[right], nums[left]
                left += 1
                not_val += 1
        
        return not_val