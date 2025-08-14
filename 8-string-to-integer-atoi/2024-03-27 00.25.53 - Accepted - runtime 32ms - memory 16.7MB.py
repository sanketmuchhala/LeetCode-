class Solution:
    def myAtoi(self, s: str) -> int:
        s = s.strip()
        if not s:
            return 0

        num, sign = 0, 1
        i = 0

        for i, char in enumerate(s):
            if i == 0 and char == '-':
                sign = -1
            elif i == 0 and char == '+':
                continue
            elif not char.isdigit():
                break
            else:
                num = num * 10 + int(char)

        # Apply sign
        num *= sign

        # Handle overflow
        if num < -2**31: return -2**31
        elif num > 2**31 -1: return 2**31 -1
        else: return num