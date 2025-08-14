class Solution:
    def minimumOperations(self, nums: List[int]) -> int:
        lookup = set()
        n = len(nums)
        for i in range(n-1,-1,-1):
            if nums[i] not in lookup:
                lookup.add(nums[i])
            else:
                return ceil((i+1)/3)
        return 0