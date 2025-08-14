class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        c=0
        while dividend > divisor:
            c+=1
            dividend-=divisor
        return c