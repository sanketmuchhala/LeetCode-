class Solution(object):
    def largestPerimeter(self, nums):
        nums.sort()
        for i in range (len(nums)-3,-1,-1):
            # print(A[i-2],A[i-1],A[i])
            if nums[i] + nums[i+1] > nums[i+2]:
                return nums[i] + nums[i+1] + nums[i+2]
            return 0