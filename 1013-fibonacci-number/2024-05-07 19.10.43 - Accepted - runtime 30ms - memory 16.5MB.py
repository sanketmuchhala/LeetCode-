class Solution:
    def fib(self, n: int) -> int:
        ans = [0,1]
        if n == 0: return 0
        for i in range(2,n+1):
            ans.append(ans[i-1]+ans[i-2])
        return ans[-1]