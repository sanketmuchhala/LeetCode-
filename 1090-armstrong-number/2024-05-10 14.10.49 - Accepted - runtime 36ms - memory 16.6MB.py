class Solution:
    def isArmstrong(self, n: int) -> bool:
        digits = []
        power = 0
        num = n
        while n:
            n, digit = n // 10, n % 10
            power += 1
            digits.append(digit)
    
        res = 0
        for digit in digits:
            res += digit ** power
            if res > num:
                return False
            
        return res == num