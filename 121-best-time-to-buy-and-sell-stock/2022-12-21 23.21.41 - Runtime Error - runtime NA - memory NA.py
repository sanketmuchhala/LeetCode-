class Solution(object):
    def maxProfit(self, prices):
        ans = 0
        maxpr , minpr = max(prices), min(prices)
        for i in range (len(prices)):
            pass