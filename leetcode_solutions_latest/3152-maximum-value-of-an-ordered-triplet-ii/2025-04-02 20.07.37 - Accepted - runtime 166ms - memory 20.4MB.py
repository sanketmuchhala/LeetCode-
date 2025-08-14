class Solution(object):
    def maximumTripletValue(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        res = maxa = maxab = 0
        for a in nums:
            res = max(res,maxab*a)
            maxab = max(maxab,maxa-a)
            maxa = max(maxa,a)
        return res
