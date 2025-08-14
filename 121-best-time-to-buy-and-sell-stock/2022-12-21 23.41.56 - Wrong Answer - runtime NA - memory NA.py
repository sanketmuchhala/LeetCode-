class Solution(object):
    def maxProfit(self, prices):
        ans = 0
        maxpr = max(prices)
        # print(maxpr)
        for i in range(len(prices)):
            if prices[i] == maxpr:
                maxind = i
        minpr = min(prices[:maxind+1])
        ans = maxpr - minpr
        return ans
