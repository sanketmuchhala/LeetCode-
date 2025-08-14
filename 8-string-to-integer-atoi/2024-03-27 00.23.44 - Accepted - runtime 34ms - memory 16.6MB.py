class Solution:
    def myAtoi(self, s: str) -> int:
        s = s.strip()
        if not s:
            return 0

        num, sign = 0, 1
        i = 0

        # Check for sign
        if s[i] == '-':
            sign = -1
            i += 1
        elif s[i] == '+':
            i += 1

        # Convert digits
        while i < len(s) and s[i].isdigit():
            num = num * 10 + int(s[i])
            i += 1

        # Apply sign
        num *= sign

        # Handle overflow
        if num < -2**31: return -2**31
        elif num > 2**31 -1: return 2**31 -1
        else: return num