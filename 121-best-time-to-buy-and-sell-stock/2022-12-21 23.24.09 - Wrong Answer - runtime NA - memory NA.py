class Solution(object):
    def maxProfit(self, prices):
        ans = 0
        prices.sort()
        return prices[-1]-prices[0]
            