class Solution:
    def runningSum(self, nums: List[int]) -> List[int]:
        running_sum = 0
        for i, num in enumerate(nums):
            running_sum += num
            nums[i] = running_sum
        return nums