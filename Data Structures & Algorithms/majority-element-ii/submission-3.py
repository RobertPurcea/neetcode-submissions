class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        count_a, count_b = 0, 0
        candidate_a, candidate_b = None, None

        # Pass 1: find up to 2 candidates
        for x in nums:
            if candidate_a == x:
                count_a += 1
            elif candidate_b == x:
                count_b += 1
            elif count_a == 0:
                candidate_a = x
                count_a = 1
            elif count_b == 0:
                candidate_b = x
                count_b = 1
            else:
                count_a -= 1
                count_b -= 1

        # Pass 2: verify actual frequencies
        threshold = len(nums) // 3
        res = []
        for c in (candidate_a, candidate_b):
            if c is not None and nums.count(c) > threshold:
                res.append(c)

        return res