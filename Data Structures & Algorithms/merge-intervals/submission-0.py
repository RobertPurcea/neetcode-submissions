class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda i: i[0])

        res = []
        for interval in intervals:
            beg, end = interval

            if res and res[-1][1] >= beg:
                res[-1][1] = max(end, res[-1][1])
            else:
                res.append([beg, end])

        return res
