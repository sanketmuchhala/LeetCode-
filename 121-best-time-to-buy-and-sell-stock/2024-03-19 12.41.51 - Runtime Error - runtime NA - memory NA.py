class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        minPr = price[0]
        maxPr = price[0]
        ret = 0
        for pr in prices:
            if pr<minpr:
                minpr=pr
                maxpr=pr
            if pr>maxpr:
                maxpr=pr
                if ret<maxpr-minpr:
                    ret = maxpr-minpr
        return ret 