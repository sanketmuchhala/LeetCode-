class Solution:
    def countGoodNumbers(self, n: int) -> int:
        return (pow(5, (n+1)//2, 10**9+7) * pow(4, n//2, 10**9+7)) % (10**9+7)
        mod = 10**9 + 7
        evens = (n + 1) // 2 
        odds = n // 2        
        return (pow(5, evens, mod) * pow(4, odds, mod)) % mod