class Solution(object):
    def maxProfit(self, prices):
        ans = 0
        maxpr , minpr = max(prices), min(prices)
        for i in range (len(prices)):
            if prices[i] == maxpr:
                maxind = i
            if prices[i] == minpr:
                minind = i
        if minind < maxind:
            ans = maxpr - minpr 
        return ans
