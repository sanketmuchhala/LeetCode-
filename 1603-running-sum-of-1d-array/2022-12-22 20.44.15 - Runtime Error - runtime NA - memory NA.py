class Solution(object):
    def runningSum(self, nums):
        ssums = [nums[0]]
        tmp = nums[0]
        for i in range(1,len(nums)):
            tmp = tmp + nums[i]
            sums.append(tmp)
        return sums