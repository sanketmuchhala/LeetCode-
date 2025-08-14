class Solution(object):
    def largestPerimeter(self, nums):
        nums.sort()
        for i in range (len(nums)):
            # print(A[i-2],A[i-1],A[i])
            if nums[i-2] + nums[i-1] > nums[i-2]:
                return nums[i-2] + nums[i-1] + nums[i-2]
        return 0