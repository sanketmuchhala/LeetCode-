class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        nums[:] = set(sorted(nums))
        return nums