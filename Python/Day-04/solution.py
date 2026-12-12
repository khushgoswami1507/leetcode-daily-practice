# LeetCode 121 - Best Time to Buy and Sell Stock
class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        max_profit=0
        min_price=10000000000000

        for i in prices:
            min_price=min(min_price, i)
            profit=i-min_price
            max_profit=max(max_profit,profit)
        return max_profit