import math as m
class Solution(object):
    def repeatedNTimes(self, nums):
        n = m.log(len(nums))/m.log(2)
        counter = {}
        for no in nums:
            counter[no] = counter.get(no, 0) + 1
        key = {i for i in counter if counter[i]==n}
        return key