class Solution:
    def myAtoi(self, s: str) -> int:
        #initialize here 
        num,sign = 0,1

        s = s.strip()
        sign = 0 if digits == '-' else 1 if digits == '+' else None

        ##
        for digits in s:
            if digits.isdigit():
                num = int(digits) + num*10

        num *= sign
        return num