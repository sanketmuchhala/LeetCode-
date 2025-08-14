class Solution:
    def myAtoi(self, s: str) -> int:
        #initialize here 
        num,sign = 0,1

        s = s.strip()
        if s[0] == '-': sign = -1
        elif s[0] == '+': sign = 1
        else: sign = 1
        
        s.join(i for i in s if i.isdigit())

        ##
        for digit in s:
            if digit.isdigit():
                num = int(digit) + num*10

        num *= sign
        return num