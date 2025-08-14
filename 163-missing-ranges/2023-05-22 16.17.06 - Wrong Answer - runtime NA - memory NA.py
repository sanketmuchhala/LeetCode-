class Solution:
    def findMissingRanges(self, nums: List[int], lower: int, upper: int) -> List[str]:
        op = []
        if len(nums) == 0: return [[lower,upper]]
        elif len(nums) == 1 and (nums[0]!=lower or nums[0]!=upper): 
            if lower <= nums[0]-1 and nums[0]+1 <= upper:
    #        print('1 ye wala')
                return [[lower,nums[0]-1],[nums[0]+1,upper]]
        if len(nums) > 1:
            if lower != 0 or nums[0] != 0:  op.append([lower,nums[0]])
            for i in range (2,len(nums)):
                op.append([nums[i-1]+1,nums[i]-1])
            op.append([nums[i]+1,upper])
            return op
        else: return []