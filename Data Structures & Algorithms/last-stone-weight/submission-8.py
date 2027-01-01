class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        max_heap = [-stone for stone in stones]
        heapq.heapify(max_heap)

        while len(max_heap) >= 2:
            a = -heapq.heappop(max_heap)
            b = -heapq.heappop(max_heap)

            if a == b:
                continue

            heapq.heappush(max_heap, -(abs(b - a)))

        return -max_heap[0] if max_heap else 0
