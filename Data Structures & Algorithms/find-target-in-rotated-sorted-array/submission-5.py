class Solution:
    def search(self, nums: List[int], target: int) -> int:
        i = -1
        left, right = 0, len(nums) - 1

        c = 0
        while left <= right:
            mid = (left + right) // 2

            if c < 50:
                print('indexes', left, mid, right)
                print('nums', nums[left], nums[mid], nums[right])
                print('-------')
                c += 1
            else:
                break

            if nums[mid] < nums[right]:
                # I'm in 2nd incr array
                if target < nums[mid]:
                    right = mid - 1
                elif target > nums[mid]:
                    if target > nums[right]:
                        right = mid - 1
                    else:
                        left = mid + 1
                else:
                    return mid
            else:
                # I'm in 1st big incr array
                if target > nums[mid]:
                    left = mid + 1
                elif target < nums[mid]:
                    if target < nums[left]:
                        left = mid + 1
                    else:
                        right = mid - 1
                else:
                    return mid

        return i
        

'''
t bigger than mid:
    if t bigger than right:
        move left
    else
        move right


[1,2,3,4,5,6]
[6,1,2,3,4,5]
[5,6,1,2,3,4]
[4,5,6,1,2,3]
[3,4,5,6,1,2]
[2,3,4,5,6,1]
[1,2,3,4,5,6]

t = 5
t = 2
[1,2,3,4,5,6]
[6,1,2,3,4,5]
[5,6,1,2,3,4]
[4,5,6,1,2,3]
[3,4,5,6,1,2]
[2,3,4,5,6,1]

5
[5,6,1,2,3,4]
t bigger than mid:
    if t bigger than right:
        move left
    else
        move right


pv = 6
pv > right -> I'm in larger array part
pv < right -> I'm in smaller array part
t < mid 

[5,1,2,3,4]
[3,4,5,1,2]
[5,1,2,3,4]
'''