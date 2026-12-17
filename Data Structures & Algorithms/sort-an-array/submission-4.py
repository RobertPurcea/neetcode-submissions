class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        n = len(nums)

        if n <= 1:
            return nums

        mid = n // 2
        left = self.sortArray(nums[:mid])
        right = self.sortArray(nums[mid:])

        l, r = 0, 0
        res = []

        while l < len(left) or r < len(right):
            if l == len(left):
                res.append(right[r])
                r += 1
            elif r == len(right):
                res.append(left[l])
                l += 1
            elif left[l] <= right[r]:
                res.append(left[l])
                l += 1
            else:
                res.append(right[r])
                r += 1
        
        return res