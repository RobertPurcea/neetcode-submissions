class Solution:
    def findMin(self, nums: List[int]) -> int:
        min_el = float('inf')
        left, right = 0, len(nums) - 1

        i = 0
        while left <= right:
            mid = (left + right) // 2

            min_el = min(min_el, nums[mid])
            # if i < 50:
            #     print(left, right, mid, min_el)
            #     i += 1
            # else:
            #     break
            if nums[mid] < nums[right]:
                right = mid - 1
            elif nums[mid] > nums[right]:
                left = mid + 1
            else:
                return min_el

        return min_el

'''
[1,2,3,4,5,6]
[6,1,2,3,4,5]
[5,6,1,2,3,4]
[4,5,6,1,2,3]
[3,4,5,6,1,2]
[2,3,4,5,6,1]
[1,2,3,4,5,6]

[incr1:: incr2::]

piv = middle
piv comp to nums[right]
nums[right] smaller => piv is middle to the right
nums[right] bigger => piv is in the correct array, piv go to the left instead 



'''