class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        # if target in nums:
        for i in range(len(nums)):
            if target == nums[i]:   return i
            elif nums[i]>target:    return i  
            else:                   
                j = len(nums)
        return j



# for i in range(len(nums)):
#     if nums[i]==target:
#         return i
#     elif nums[i]>target:
#         return i   
#     else:
#         j=len(nums)
# return j       