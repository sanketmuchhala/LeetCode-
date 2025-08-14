class Solution:
    def fib(self, n: int) -> int:
        gr = (1+5**0.5)/2
        return int((gr**n+1)/5**0.5)