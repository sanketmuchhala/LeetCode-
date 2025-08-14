class Solution:
    def reverse(self, x: int) -> int:
        s=0
        if x<0:
            x=x*-1
            s=1
        xi=str(x)
        x = int(xi[::-1])
        if s==1:
            x = x * -1
        if x>=pow(2,31) or x<pow(-2,31): return 0
        else: return x
