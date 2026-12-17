class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left = []
        right = []
        curr = 1

        for i, val in list(enumerate(nums)):
            left.append(curr)

            curr *= val

        curr = 1
        for i, val in reversed(list(enumerate(nums))):
            right.append(curr)

            curr *= val

        right.reverse()
        
        res = []
        for i in range(len(nums)):
            res.append(left[i] * right[i])

        # print(left, right)
        return res