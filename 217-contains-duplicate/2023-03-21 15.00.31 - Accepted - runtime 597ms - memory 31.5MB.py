class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        counterr = {}
        for x in nums:
            counterr[x] = counterr.get(x, 0) + 1
        # print(counterr)
        if all(x==1 for x in counterr.values()): return False
        else: return True