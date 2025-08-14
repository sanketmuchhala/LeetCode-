class Solution:
    def findMissingRanges(self, nums: List[int], lower: int, upper: int) -> List[List[int]]:

        missing_ranges = []
        
        if len(nums) > 0:
            if lower < nums[0]:
                missing_ranges.append(getRange(lower, nums[0] - 1))
            
            for i in range(len(nums) - 1):
                if nums[i + 1] != nums[i] + 1:
                    missing_ranges.append(getRange(nums[i] + 1, nums[i + 1] - 1))
            
            if nums[-1] < upper:
                missing_ranges.append(getRange(nums[-1] + 1, upper))
        
        else:
            missing_ranges.append(getRange(lower, upper))
        
        return missing_ranges

    def getRange(start: int, end: int) -> str:
        if start == end:
            return str(start)
        else:
            return str(start) + "->" + str(end)
