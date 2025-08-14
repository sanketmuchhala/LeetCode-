class Solution(object):
    def mySqrt(self, x):
        ans = 0
        for i in range (x/2+1):
            if i**2 == x:
                ans = i
        return x