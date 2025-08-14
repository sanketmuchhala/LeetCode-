class Solution:
    def myAtoi(self, s: str) -> int:
        #initialize here 
        num,sign = 0,1

        s = s.strip()
        if s[0] == '-': 
            sign = -1
            s=s[1:]
        elif s[0] == '+': 
            sign = 1
            s=s[1:]

        ##
        for digit in s:
            if digit.isdigit():
                num = int(digit) + num*10
            else: break

        num *= sign

        return num