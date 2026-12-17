class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        left = 0

        for curr in nums:
            if curr != val:
                nums[left] = curr
                left += 1

        return left