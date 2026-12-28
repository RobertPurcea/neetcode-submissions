class TimeMap:
    def __init__(self):
        self.state = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if not key in self.state:
            self.state[key] = [[value, timestamp]]
        else:
            self.state[key].append([value, timestamp])
        
    def get(self, key: str, timestamp: int) -> str:
        res = ''

        if not key in self.state:
            return res
        
        if not self.state[key]:
            return res

        max_timestamp = float('-inf')
        bucket_list = self.state[key]
        left = 0
        right = len(bucket_list) - 1
        while left <= right:
            mid = (left + right) // 2
            mid_value = bucket_list[mid][0]
            mid_timestamp = bucket_list[mid][1]

            if timestamp >= mid_timestamp:
                left = mid + 1
                if mid_timestamp >= max_timestamp:
                    max_timestamp = mid_timestamp
                    res = mid_value
            elif timestamp < mid_timestamp:
                right = mid - 1

        return res

'''
1 3 5 7 9

target < 5 -> right = mid - 1
3: target > 3 -> update max. left = left + 1

{}

{alice: happy, timestamp}
{alice: sad, timestamp}

{alice: [{val: happy, timestamp: 1}, {value: sad, timestamp: 3}]}
find target <= timestamp, return val

'''