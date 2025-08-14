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
            if nums[i]!=0:
                op.append(int(prod/nums[i]))
            else:
                op.append(int(prod/1))
        return op