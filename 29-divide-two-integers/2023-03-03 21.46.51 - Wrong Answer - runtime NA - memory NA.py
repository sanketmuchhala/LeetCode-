class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        s=0
        c=0
        if dividend<0 or divisor<0: 
            s=-1
            if dividend<0: divident= -dividend
            if divisor<0: divisor= -divisor
        if dividend==0: 
            return c
        if divisor==1: 
            return 1
        else:
            while dividend >= divisor:
                c+=1
                dividend-=divisor
        if s==-1: return c*-1
        else: return c