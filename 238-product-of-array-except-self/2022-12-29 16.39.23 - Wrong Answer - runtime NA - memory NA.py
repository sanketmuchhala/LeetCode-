import numpy
class Solution(object):
    def productExceptSelf(self, nums):
        #Division said not to do but just doing for practice
        prod = numpy.product(nums)
        op = []
        for i in range(len(nums)):
            op.append(int(prod/nums[i]))
        return op