class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        counter = {x:nums.count(x) for x in nums}
            
        return counter[max(list(counter.values()))]