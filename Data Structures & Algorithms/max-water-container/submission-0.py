class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left, right = 0, len(heights) - 1
        max_vol = 0

        while left < right:
            w = right - left
            h = min(heights[left], heights[right])

            curr_volume = w * h
            max_vol = max(max_vol, curr_volume)

            if heights[left] <= heights[right]:
                left += 1
            else:
                right -= 1
        
        return max_vol




'''
j - i = width
height = min(j , i)

width x height = storage size

'''