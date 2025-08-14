import math
class Solution(object):
    def repeatedNTimes(self, nums):
        n = math.ceil(math.log(len(nums))/math.log(2))
        # print(n)
        counter = {}
        for no in nums:
            counter[no] = counter.get(no, 0) + 1
        # print(counter)
        key = [i for i in counter if counter[i]==n]
        return key[0]