class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        count = -1
        intervals.sort(key=lambda i: i[0])

        prev_start, prev_end = float('inf'), float('inf')
        for curr_start, curr_end in intervals:
            if curr_start < prev_end:
                count += 1
                
                if curr_end < prev_end:
                    prev_start = curr_start
                    prev_end = curr_end
            else:
                    prev_start = curr_start
                    prev_end = curr_end


        print(intervals)

        return count
'''
---
-----
--
 ---
 -------
    --------

all starting with same start need to be reduced to 1, where end is smallest
[1, 3] [2, 4] [2, 5]
keep lowest end on any overlapping intervals?

'''