import collections
class Solution(object):
    def repeatedNTimes(self, nums):
        count = collections.Counter(nums)
        for k in count:
            if count[k] > 1:
                return k