class KthLargest:
    def __init__(self, k: int, nums: List[int]):
        heapq.heapify(nums)

        self.k = k
        self.minHeap = nums

        while len(self.minHeap) > k:
            heapq.heappop(self.minHeap)

    def add(self, val: int) -> int:
        heapq.heappush(self.minHeap, val)

        while len(self.minHeap) > self.k:
            heapq.heappop(self.minHeap)

        return self.minHeap[0]

