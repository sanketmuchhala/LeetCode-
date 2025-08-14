class Solution:
    def arraySign(self, nums: List[int]) -> int:
        prod = 1
        for no in nums: 
            prod*=no
        if prod == 0: return 0
        else: return int(prod/abs(prod))
