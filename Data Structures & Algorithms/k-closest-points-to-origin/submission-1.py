class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        min_heap = [(math.sqrt(point[0]**2 + point[1]**2), point) for point in points]

        heapq.heapify(min_heap)

        res = []
        while min_heap and k > 0:
            res.append(heapq.heappop(min_heap)[1])
            k -= 1

        return res




