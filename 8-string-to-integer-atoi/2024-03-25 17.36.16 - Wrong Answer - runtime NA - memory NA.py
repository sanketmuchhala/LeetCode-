class Solution:
    def myAtoi(self, s: str) -> int:
        #initialize here 
        num,sign = 0,1
        s = s.strip()
        ##
        for digit in s:
            # if digit == ' ':
            #     continue
            if digit in ['+','-']: 
                if digit == '-': 
                    sign = -1
                elif digit == '+': 
                    sign = 1
                continue
            if digit.isdigit():
                num = int(digit) + num*10
            else: break

        num *= sign

        if num < -2**31: return -2**31
        elif num > 2**31 -1: return 2**31 -1
        else: return num