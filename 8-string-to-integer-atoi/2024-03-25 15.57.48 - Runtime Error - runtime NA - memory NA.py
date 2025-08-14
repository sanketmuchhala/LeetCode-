class Solution:
    def myAtoi(self, s: str) -> int:
        #initialize here 
        num,sign = 0,1

        s = s.strip()
        if s[0] == '-': sign = 0
        elif s[0] == '+': sign = 1
        elseL sign = 1

        ##
        for digit in s:
            if digit.isdigit():
                num = int(digit) + num*10

        num = sign * num
        return num