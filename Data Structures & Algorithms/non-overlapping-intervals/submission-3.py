class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda i: i[0])

        count = 0
        prev_start, prev_end = intervals[0]
        for curr_start, curr_end in intervals[1:]:
            if curr_start < prev_end:
                count += 1
                prev_start = prev_start if prev_end < curr_end else curr_start
                prev_end = prev_end if prev_end < curr_end else curr_end 
            else:
                prev_start = curr_start
                prev_end = curr_end 

        return count
