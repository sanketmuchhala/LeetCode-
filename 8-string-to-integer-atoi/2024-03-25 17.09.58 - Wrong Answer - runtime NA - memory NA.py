class Solution:
    def myAtoi(self, s: str) -> int:
        #initialize here 
        num,sign = 0,1

        s = s.strip()
        if s[0] == '-': 
            sign = -1
        elif s[0] == '+': 
            sign = 1

        ##
        for digit in s:
            if digit in ['+','-']: continue 
            if digit.isdigit():
                num = int(digit) + num*10
            else: break

        num *= sign

        if num < -2**31: return -2**31
        elif num > 2**31 -1: return 2**31 -1
        else: return num