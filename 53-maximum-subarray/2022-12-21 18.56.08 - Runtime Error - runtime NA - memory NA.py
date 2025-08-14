from itertools import combinations

class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        def sub_lists(my_list):
            subs = []
            for i in range(0, len(my_list)+1):
                temp = [list(x) for x in combinations(my_list, i)]
                temp = sum(temp)
            if len(temp)>0:
                subs.extend(temp)
            return subs
        
        return max(sub_lists(nums))
        