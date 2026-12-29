from collections import defaultdict

class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        res = []
        locations = defaultdict(list)

        for i in range(len(s)):
            locations[s[i]].append(i)
        
        prev_start = None
        prev_end = None
        for key, val in locations.items():
            curr_start, curr_end = val[0], val[-1]

            
            if prev_start == None and prev_end == None:
                prev_start = curr_start
                prev_end = curr_end
                continue
            
            # if no overlap
            if curr_start > prev_end:
                res.append(prev_end - prev_start + 1)
                prev_start = curr_start
                prev_end = curr_end
            else:
                prev_start = min(curr_start, prev_start)
                prev_end = max(curr_end, prev_end)

        res.append(prev_end - prev_start + 1)
        return res

'''
1 3 - 2 4 => 1 4
1 3 5 8 => res.append, reset interval
1 3 - 2 2 => 1 3

'''
        
# ----
#  ----
#  --
#       -----

'''
xyxxyzbzbbisl


'''