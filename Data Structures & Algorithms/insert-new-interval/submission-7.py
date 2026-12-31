class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        new_start, new_end = newInterval
        res = []

        if not intervals:
            return [newInterval]

        i = 0
        while i < len(intervals):
            while i < len(intervals):
                start, end = intervals[i]
                contained_start = new_start >= start and new_start <= end
                contained_end = new_end <= end and new_end >= start
                completely_contained = new_start <= start and new_end >= end

                if not (contained_end or contained_start or completely_contained):
                    break

                start, end = intervals[i]
                contained_start = new_start >= start and new_start <= end
                contained_end = new_end <= end and new_end >= start
                completely_contained = new_start <= start and new_end >= end

                if contained_start or completely_contained:
                    new_start = min(new_start, start)
                if contained_end or completely_contained:
                    new_end = max(new_end, end)

                i += 1
            
            if i == len(intervals):
                res.append([new_start, new_end])
                return res

            # guaranteed no overlap, new interval will be either smaller or bigger
            if new_end < start or i == len(intervals):
                res.append([new_start, new_end])
                res.extend(intervals[i:])
                return res
            else:
                res.append([start, end])

            i += 1

        res.append([new_start, new_end])

        return res
