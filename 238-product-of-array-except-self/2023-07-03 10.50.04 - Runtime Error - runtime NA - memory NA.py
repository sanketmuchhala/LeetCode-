class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        prod, arr = 1,[]

        for i in nums:
            prod = prod * i
            
        for i in range (len(nums)):
            nums[i] = int(prod/nums[i])
        
        return nums