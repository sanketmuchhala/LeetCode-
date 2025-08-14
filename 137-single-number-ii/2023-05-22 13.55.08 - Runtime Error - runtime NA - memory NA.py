class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        return set(3 * sum(set(nums)) - sum(nums))