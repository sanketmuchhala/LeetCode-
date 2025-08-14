import numpy
class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        #Division said not to do but just doing for practice
        prod = numpy.product(nums)
        op = []
        for i in range (nums):
            op.append(prod/num[i])
        return op