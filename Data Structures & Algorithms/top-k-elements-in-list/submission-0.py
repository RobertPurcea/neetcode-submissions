from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        c = Counter(nums)

        most_common = c.most_common(k)

        res = []
        for el in most_common:
            res.append(el[0])

        return res
        