class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        negative_stones = [-stone for stone in stones]
        heapq.heapify(negative_stones)

        while len(negative_stones) >= 2:
            a = -heapq.heappop(negative_stones)
            b = -heapq.heappop(negative_stones)

            print("a, b", a, b)

            if a < b:
                print("a smaller than b, push", -(b - a))
                heapq.heappush(negative_stones, -(b - a))
            else:
                heapq.heappush(negative_stones, -(a - b))
        
        if not negative_stones:
            return 0

        return -negative_stones[0]
