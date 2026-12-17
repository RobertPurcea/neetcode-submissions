class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0
        max_profit = 0

        for right in range(len(prices)):
            curr_profit = prices[right] - prices[left]

            max_profit = max(max_profit, curr_profit)

            while prices[left] > prices[right]:
                left += 1
        
        return max_profit

        

# if maxProfit <= 0 return 0
# [10,1,5,6,7,1]
# [4,1,5,6,7,1]

# 