class Solution:
    def singleNumber(self, nums: List[int]) -> List[int]:
        counter = {x:nums.count(x) for x in nums}
        l = []
        for key, value in counter.items():
            if 1 == value:
               l.append(key)
        return l