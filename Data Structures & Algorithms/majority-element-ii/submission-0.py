from collections import Counter

class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        c = Counter(nums)
        res = []

        for key, freq in c.items():
            if freq > len(nums) / 3:
                res.append(key)
            
        return res 