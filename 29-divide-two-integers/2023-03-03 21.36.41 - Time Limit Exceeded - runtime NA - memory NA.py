class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        c=0
        s=0
        if dividend<0 or divisor<0: 
            s=-1
            abs(dividend)
            abs(divisor)
        while dividend > divisor:
            c+=1
            dividend-=divisor
        if s==-1: return c*-1
        else: return c