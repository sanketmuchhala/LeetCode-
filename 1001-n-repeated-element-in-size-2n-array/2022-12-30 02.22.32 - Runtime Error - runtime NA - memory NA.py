import math
class Solution(object):
    def repeatedNTimes(self, nums):
        n = math.log(len(nums))/math.log(2)
        counter = {}
        for no in nums:
            counter[no] = counter.get(no, 0) + 1
        key = {i for i in counter if counter[i]==n}
        return key