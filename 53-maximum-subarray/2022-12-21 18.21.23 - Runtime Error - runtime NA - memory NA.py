from itertools import combinations

class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        def sub_lists(nums):
            sublists = []
            for i in range(1,len(nums)+1):
                for j in range (1,i):
                    sublists.append(nums[j:i])
            return sublists
        
        l1 = []
        [l1.append(sum(i)) for i in sub_lists(nums)]
        return max(l1)

