class Solution:
    def mySqrt(self, x: int) -> int:
        # for 0 and 1, the square roots are themselves
        if x < 2:
            return x
        
        # considering the equation values
        y = x
        z = (y + (x/y)) / 2
        
        # as we want to get upto 5 decimal digits, the absolute difference should not exceed
        # 0.00001
        while abs(y - z) >= 0.00001:
            y = z
            z = (y + (x/y)) / 2
        
        return z