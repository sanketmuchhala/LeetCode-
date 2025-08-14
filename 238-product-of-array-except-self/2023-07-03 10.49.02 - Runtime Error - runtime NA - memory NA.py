class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        for i in nums:
            prod = prod * i
            
        for i in range (len(nums)):
            nums[i] = prod//nums[i]
        
        return nums