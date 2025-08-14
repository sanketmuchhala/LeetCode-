class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        counter = {x:nums.count(x) for x in nums}
	    
        return max(list(counter.values()))