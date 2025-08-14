class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        counter = {x:nums.count(x) for x in nums}
        return counter[1]