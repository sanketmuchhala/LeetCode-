class Solution:
    def isArmstrong(self, n: int) -> bool:
        power, num, res = len(str(n)), n, 0
        while n:
            n, digit = n // 10, n % 10
            res += digit ** power
        return res == num