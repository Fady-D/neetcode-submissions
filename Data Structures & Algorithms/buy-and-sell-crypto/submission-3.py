class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        right = len(prices) - 1
        left = right - 1

        while left >= 0:
            if (prices[left] > prices[right]):
                right = left
            else:
                profit = prices[right] - prices[left]
                max_profit = max(max_profit, profit)
            
            left -= 1

        return max_profit



