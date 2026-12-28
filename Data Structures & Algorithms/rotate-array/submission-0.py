class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        clone = nums[:]

        for i in range(len(clone)):
            target_index = (i + k) % len(nums)

            nums[target_index] = clone[i]




'''
i = 0
n = 8
k = 4
4 

i + k
7 + 4 = 11 % 8 = 3 perfect
13 % 8 = 5 but index is 4


'''