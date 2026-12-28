from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        dq = deque()  # stores indices; values in nums[dq] stay decreasing
        res = []

        for i, val in enumerate(nums):
            while dq and nums[dq[-1]] <= val:
                dq.pop()

            dq.append(i)

            if dq[0] <= i - k:
                dq.popleft()

            if i >= k - 1:
                res.append(nums[dq[0]])

        return res