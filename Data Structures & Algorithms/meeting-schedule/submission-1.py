"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key=lambda interval: interval.start)
        if len(intervals) <= 1:
            return True

        for i in range(len(intervals) - 1):
            curr_start, curr_end = intervals[i].start, intervals[i].end
            next_start, next_end = intervals[i + 1].start, intervals[i + 1].end

            overlap = min(curr_end, next_end) - max(curr_start, next_start)

            if overlap > 0:
                return False
            # if curr_end > next_start and curr_start < next_end: 
            #     return False

        return True





'''
-----
   -----

    -----
------

-----
        -----
'''