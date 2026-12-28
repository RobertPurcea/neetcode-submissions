class Solution:
    def fourSum(self, nums: List[int], target: int):
        nums.sort()
        n = len(nums)
        result = []

        for o in range(n - 3):
            if o > 0 and nums[o] == nums[o - 1]:
                continue

            for i in range(o + 1, n - 2):
                if i > o + 1 and nums[i] == nums[i - 1]:
                    continue

                left, right = i + 1, n - 1

                while left < right:
                    current_sum = nums[o] + nums[i] + nums[left] + nums[right]

                    if current_sum < target:
                        left += 1
                    elif current_sum > target:
                        right -= 1
                    else:
                        result.append([nums[o], nums[i], nums[left], nums[right]])

                        left += 1
                        right -= 1

                        while left < right and nums[left] == nums[left - 1]:
                            left += 1

                        while left < right and nums[right] == nums[right + 1]:
                            right -= 1

        return result
      


'''
sort array
i, j if < target decrease j otherwise increase i

3sum
fix first el
2 sum on the rest for target - first el 

4 sum
fix first 2 el
3 sum then 2 sum 
orrr
can we do 2 searches at same time on 2 halves of the array?

'''