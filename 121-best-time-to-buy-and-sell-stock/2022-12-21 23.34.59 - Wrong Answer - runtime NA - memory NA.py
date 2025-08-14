class Solution(object):
    def maxProfit(self, prices):
        ans = 0
        minpr = min(prices)
        for i in range(len(prices)):
            if prices[i] == minpr:
                minind = i
        maxpr = max(prices[minind:])
        ans = maxpr - minpr
        return ans
