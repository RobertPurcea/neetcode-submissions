class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        intervals.append(newInterval)

        return self.merge(intervals)

        
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda i: i[0])

        res = []
        for curr_beg, curr_end in intervals:
            if res and curr_beg <= res[-1][1]:
                res[-1][1] = max(curr_end, res[-1][1])
            else:
                res.append([curr_beg, curr_end])

        return res
