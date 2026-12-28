import math 

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left, right = 1, max(piles)
        min_eating_speed = max(piles)

        while left <= right:
            speed_to_test = (left + right) // 2

            curr_h = 0
            for pile in piles:
                curr_h += math.ceil(float(pile) / speed_to_test)
            print(speed_to_test, curr_h)

            if curr_h <= h:
                min_eating_speed = min(min_eating_speed, speed_to_test)
                right = speed_to_test - 1
            elif curr_h > h:
                left = speed_to_test + 1
        
        return min_eating_speed

'''
bananas [1, 4, 3, 2, 8 ,10, 1]
speeds [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

BIGGER BIGGER BIGGER PERFECT SMALLER SMALLER SMALLER SMALLER

FALSE TRUE TRUE TRUE
speed 2
1 + 2 + 2 + 1 = 6 h 
'''
            



