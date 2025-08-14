class Solution(object):
    def myPow(self, x, n):
        ans = x
        if n>0:
            for i in range (1,n):
                ans = ans*x
        else:
            ans = pow(x,n)
        return float(ans)