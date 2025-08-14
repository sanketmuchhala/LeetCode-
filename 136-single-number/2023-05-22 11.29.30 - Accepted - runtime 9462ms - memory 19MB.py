class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        counter = {x:nums.count(x) for x in nums}
        for key, value in counter.items():
            if 1 == value:
                return key