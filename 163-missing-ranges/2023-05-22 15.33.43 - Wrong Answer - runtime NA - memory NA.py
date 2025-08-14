class Solution:
    def findMissingRanges(self, nums: List[int], lower: int, upper: int) -> List[List[int]]:
        op = []
        if len(nums) > 1:
            for i in range (2,len(nums)):
                op.append([nums[i-1]+1,nums[i]-1])
            op.append([nums[i]+1,upper])
            return op
        else: return []