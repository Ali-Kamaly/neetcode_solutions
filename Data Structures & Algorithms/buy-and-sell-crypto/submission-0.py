class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        min_val = prices[0]

        for i in prices:
            profit = i - min_val
            min_val = min(min_val, i)
            max_profit = max(max_profit, profit)
        
        return max_profit