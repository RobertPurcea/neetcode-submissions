class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix_counts = {}
        curr_sum = 0
        total = 0

        for num in nums:
            curr_sum += num

            diff = curr_sum - k
            if diff == 0:
                total += 1
            if diff in prefix_counts:
                total += prefix_counts[diff]

            prefix_counts[curr_sum] = prefix_counts.get(curr_sum, 0) + 1

        return total 