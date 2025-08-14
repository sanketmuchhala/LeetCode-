class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        
        def sub_lists(nums):
            sublists = []
            for i in range(len(nums)+1):
                for j in range (i):
                    sublists.append(nums[j:i])
            return sublists
        
        l1 = []
        [l1.append(sum(i)) for i in sub_lists(nums)]
        return max(l1)

