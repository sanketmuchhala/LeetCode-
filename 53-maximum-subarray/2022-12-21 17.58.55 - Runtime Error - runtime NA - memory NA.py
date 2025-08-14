from itertools import combinations

class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        def combs(a):
            if len(a) == 0:
                return [[]]
            cs = []
            for c in combs(a[1:]):
                cs += [c, c+[a[0]]]
            return cs
        
        return max(list(sum(combs(nums))))