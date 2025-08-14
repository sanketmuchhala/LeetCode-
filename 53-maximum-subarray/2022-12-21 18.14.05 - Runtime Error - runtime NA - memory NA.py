from itertools import combinations

class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        def sub_lists(nums):
            sublists = []
            for i in range(1,nums+1):
                for j in range (1,i):
                    sublists.append(nums[j:i])
