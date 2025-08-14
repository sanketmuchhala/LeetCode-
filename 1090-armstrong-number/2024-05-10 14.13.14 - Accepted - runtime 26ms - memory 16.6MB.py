class Solution:
    def isArmstrong(self, n: int) -> bool:
        digits, power, num, res = [], len(str(n)), n, 0
        while n:
            n, digit = n // 10, n % 10
            digits.append(digit)
            res += digit ** power
            # if res > num:
            #     return False
        return res == num