class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        left = 0
        c = Counter()

        for right in range(len(nums)):
            c[nums[right]] += 1

            while right - left > k:
                c[nums[left]] -= 1
                if c[nums[left]] <= 0:
                    del c[nums[left]]
                left += 1

            if len(c) < right - left + 1:
                return True

        return False

'''
index diff max equal to k
equal values
'''