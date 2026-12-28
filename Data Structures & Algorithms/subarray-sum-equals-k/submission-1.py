class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        d = { 0 : 1}
        s = 0
        total = 0

        for i, val in enumerate(nums):
            s += val

            diff = s - k
            if diff in d:
                total += d[diff]
                
            if s in d:
                d[s] += 1
            else:
                d[s] = 1


        
        return total