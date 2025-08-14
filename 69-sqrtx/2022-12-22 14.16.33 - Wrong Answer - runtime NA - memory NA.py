class Solution(object):
    def mySqrt(self, x):
        ans = 0
        for i in range (x/2):
            if i**2 == x:
                ans = x
        return x