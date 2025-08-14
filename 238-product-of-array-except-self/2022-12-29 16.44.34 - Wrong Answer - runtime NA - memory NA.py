import numpy
class Solution(object):
    def productExceptSelf(self, nums):
        #Division said not to do but just doing for practice
        op = []
        if 0 in nums:
            prod = 1
            prod0 = 0
            for x in nums:
                if x!=0:
                    prod*=x
            for i in range(len(nums)):
                if nums[i]!=0:
                    op.append(int(prod0/nums[i]))
                else:
                    op.append(int(prod/1))
            return op
        else:
            prod = 1
            for x in nums:
                if x!=0:
                    prod*=x
            for i in range(len(nums)):
                    op.append(int(prod/nums[i]))
            return op