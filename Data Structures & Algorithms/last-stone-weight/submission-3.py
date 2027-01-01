class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        negative_stones = [-stone for stone in stones]
        heapq.heapify(negative_stones)

        while len(negative_stones) >= 2:
            a = -heapq.heappop(negative_stones)
            b = -heapq.heappop(negative_stones)

            print("a, b", a, b)

            if a < b:
                heapq.heappush(negative_stones, -(abs(b - a)))
            else:
                heapq.heappush(negative_stones, -(abs(b - a)))
        
        if not negative_stones:
            return 0

        return -negative_stones[0]
