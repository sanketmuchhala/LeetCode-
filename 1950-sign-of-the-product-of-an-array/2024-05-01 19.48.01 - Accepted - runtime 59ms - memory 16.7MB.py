class Solution:
    def arraySign(self, nums: List[int]) -> int:
        count = 0
        zero = 1
        for no in nums: 
            if no == 0: zero = 0
            if no < 0: count += 1
        if zero == 0: return 0
        if count%2==0: return 1
        else: return -1
