class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        right = k
        c = Counter()

        if len(nums) <= k:
            return len(set(nums)) != len(nums)

        for right in range(len(nums)):
            left = right - k
            if len(set(nums[left:right + 1])) != len(nums[left:right + 1]):
                return True

        return False

'''
index diff max equal to k
equal values


'''