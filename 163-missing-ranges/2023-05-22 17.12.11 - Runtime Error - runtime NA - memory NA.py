class Solution:
    def findMissingRanges(self, nums: List[int], lower: int, upper: int) -> List[List[int]]:
        op = []
            
            # Check if the given list is empty
            if len(nums) == 0: 
                return [lower,upper]
                
            # Lower to first element of list
            elif nums[0]>lower: 
                    op.append([lower,nums[0]-1])
                    
            # Check for missing numbers in the list
            for i in range(1, len(nums)):
                if nums[i] - nums[i-1] > 1:
                    op.append([nums[i-1]+1, nums[i]-1])
                    
            # Last number of the list to upper
            if nums[-1] < upper:
                op.append([nums[-1]+1,upper])
                
            return op