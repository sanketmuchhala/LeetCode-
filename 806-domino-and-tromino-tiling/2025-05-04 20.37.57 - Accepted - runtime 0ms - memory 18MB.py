class Solution:
    def numTilings(self, n: int) -> int:
        # Solution 1: First Thought/Approach
        mod = 10**9 + 7
        dp = [0] * (n + 1)
        dp[0] = 1
        if n >= 1: dp[1] = 1
        if n >= 2: dp[2] = 2
        for i in range(3, n + 1):
            dp[i] = (2 * dp[i - 1] + dp[i - 3]) % mod
        return dp[n]
        # Time: O(n)
        # Space: O(n)


        # Solution 2: Optimized for Space
        mod = 10**9 + 7
        if n == 0: return 1
        if n == 1: return 1
        if n == 2: return 2
        a, b, c = 1, 1, 2  # dp[0], dp[1], dp[2]
        for _ in range(3, n+1):
            a, b, c = b, c, (2 * c + a) % mod
        return c
        # Time: O(n)
        # Space: O(1)