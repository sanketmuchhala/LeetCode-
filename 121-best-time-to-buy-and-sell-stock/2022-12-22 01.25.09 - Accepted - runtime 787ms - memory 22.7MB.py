class Solution(object):
    def maxProfit(self,prices):
        ans = 0
        minpr = prices[0]
        maxpr = prices[0]
        for pr in prices:
            if pr < minpr:
                minpr = pr
                maxpr = pr
            if pr > maxpr:
                maxpr = pr
                if ans < maxpr - minpr:
                    ans = maxpr - minpr
        return (ans)