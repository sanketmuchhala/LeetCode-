class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        try:
            if target in nums:
                return nums.index(target)
        
        except: return len(nums)
        