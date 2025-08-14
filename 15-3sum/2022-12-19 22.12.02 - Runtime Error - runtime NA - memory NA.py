class Solution:
    def threeSum(self, nums: List[int], target: int) -> List[int]:
        for i in range (len(nums)):
            for j in range (i+1, len(nums)):
                for k i range (j+1, len(nums)):
                if nums[i] + nums[j] + nums[k] == target:
                    return[i,j,k]