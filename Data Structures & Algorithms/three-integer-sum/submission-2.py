from typing import List

def twoSum(numbers: List[int], target: int) -> List[List[int]]:
    left, right = 0, len(numbers) - 1
    res = []

    while left < right:
        curr_sum = numbers[left] + numbers[right]

        if curr_sum == target:
            res.append([left, right])
            left += 1
            right -= 1
            # Skip duplicates to avoid duplicate pairs
            while left < right and numbers[left] == numbers[left - 1]:
                left += 1
            while left < right and numbers[right] == numbers[right + 1]:
                right -= 1
        elif curr_sum < target:
            left += 1
        else:
            right -= 1

    return res

class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []

        if not nums or len(nums) < 3:
            return []

        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            two_sum_res = twoSum(nums[i+1:], -nums[i])
            
            for i1, i2 in two_sum_res:
                res.append([nums[i], nums[i1 + i + 1], nums[i2 + i + 1]])

        return res