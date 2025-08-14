from itertools import combinations

class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        list_combinations = list()
        for n in range(len(sample_list) + 1):
            list_combinations += sum(list(combinations(sample_list, n)))
        
        return max(list_combinations)