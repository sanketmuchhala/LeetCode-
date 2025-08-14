class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        # d1,d2 = {},{}
        return len(set(nums)) != len(nums) 