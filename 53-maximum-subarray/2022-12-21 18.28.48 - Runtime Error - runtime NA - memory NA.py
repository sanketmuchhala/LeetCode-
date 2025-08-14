from itertools import combinations

class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        
        l1 = []
        [l1.append(sum(i)) for i in combinations(nums)]
        return max(l1)

