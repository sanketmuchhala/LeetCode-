from itertools import combinations

class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        list_combinations = list()
        for n in range(len(nums) + 1):
            list_combinations += sum(list(combinations(nums, n)))
        
        return max(list_combinations)