class Solution(object):
    def myPow(self, x, n):
        ans = x
        for i in range (1,n):
            ans = ans*x
        return float(ans)