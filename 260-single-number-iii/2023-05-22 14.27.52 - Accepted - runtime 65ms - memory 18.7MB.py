class Solution:
    def singleNumber(self, nums: List[int]) -> List[int]:
        num_set = set()
        [num_set.remove(num) if num in num_set else num_set.add(num) for num in nums]
        return list(num_set)