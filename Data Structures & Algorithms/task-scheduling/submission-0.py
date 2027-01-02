class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        max_heap = [-val for val in Counter(tasks).values()]
        heapq.heapify(max_heap)

        queue = deque()

        time = 0

        while max_heap or queue:
            largest_count = -heapq.heappop(max_heap) if max_heap else 0

            if largest_count > 1:
                largest_count -= 1
                queue.append((largest_count, time + n))
            
            if queue and queue[0][1] == time:
                heapq.heappush(max_heap, -queue[0][0])
                queue.popleft()

            time += 1

        return time
