class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        counterr = {}
        for x in nums:
            counterr[w] = counterr.get(w, 0) + 1
        print(counterr)