import numpy
class Solution(object):
    def productExceptSelf(self, nums):
        #Division said not to do but just doing for practice
        prod = 1
        for x in nums:
            if x!=0:
                prod*=x
        op = []
        for i in range(len(nums)):
            op.append(int(prod/nums[i]))
        return op