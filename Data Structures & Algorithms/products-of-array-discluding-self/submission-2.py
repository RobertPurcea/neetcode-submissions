class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left = [None] * len(nums)
        right = [None] * len(nums)
        res = [None] * len(nums)
        curr = 1

        for i, val in list(enumerate(nums)):
            left[i] = curr

            curr *= val

        curr = 1
        for i, val in reversed(list(enumerate(nums))):
            right[i] = curr

            curr *= val

        for i in range(len(nums)):
            res[i] = left[i] * right[i]

        return res