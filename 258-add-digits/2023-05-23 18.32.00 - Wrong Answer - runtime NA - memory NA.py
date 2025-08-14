class Solution:
    def addDigits(self, num: int) -> int:
        dg = 0
        while num > 0:
            dg = dg + num//10
            num = num // 10
            if num == 0 and dg > 9:
                num = dg
                dg = 0
        return dg