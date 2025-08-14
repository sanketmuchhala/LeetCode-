class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        l,r = 0,len(nums)-1
        while r >= l:
            p = (l+r) // 2
            if nums[p] == target:   return p
            elif target < nums[p]:  r = p-1
            else:                   l = p+1
        return l