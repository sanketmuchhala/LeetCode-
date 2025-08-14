class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        minPr = prices[0]
        maxPr = prices[0]
        ret = 0
        for pr in prices:
            if pr<minPr:
                minPr=pr
                maxPr=pr
            if pr>maxPr:
                maxPr=pr
                if ret<maxPr-minPr:
                    ret = maxPr-minPr
        return ret 