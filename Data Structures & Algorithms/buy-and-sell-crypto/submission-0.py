class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        mini = float('inf')
        for i in range (len(prices)):
            if prices[i] < mini:
                mini = prices[i]
            if profit < prices[i] - mini:
                profit = prices[i] - mini
        return profit
            
        