class Solution(object):
    def runningSum(self, nums):
        sums = [nums[0]]
        for i in range(l1,en(nums)):
            sums.append(nums[i-1]+nums[i])
        return sums