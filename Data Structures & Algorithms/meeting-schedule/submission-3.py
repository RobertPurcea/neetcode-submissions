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

        for curr, nxt in pairwise(intervals):
            curr_start, curr_end = curr.start, curr.end
            next_start, next_end = nxt.start, nxt.end

            overlap = min(curr_end, next_end) - max(curr_start, next_start)

            if overlap > 0:
                return False

        return True
