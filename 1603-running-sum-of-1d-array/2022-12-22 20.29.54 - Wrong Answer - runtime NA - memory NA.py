class Solution(object):
    def runningSum(self, nums):
        sums = [nums[0]]
        for i in range(1,len(nums)):
            sums.append(nums[i-1]+sums[i-1])
        return sums