class Solution:
    def myAtoi(self, s: str) -> int:
        #initialize here 
        num,sign = 0,1

        s = s.strip()
        sign = 0 if s[0] == '-' else 1 if s[0] == '+' else None
        print(sign)
        
        ##
        for digit in s:
            if digit.isdigit():
                num = int(digit) + num*10

        num = sign * num
        print(num)
        return num