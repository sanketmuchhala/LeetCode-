class Solution:
    def myAtoi(self, s: str) -> int:
        #initialize here 
        num,sign,flag = 0,1,0
        s = s.strip()
        # print(s)
        ##
        for i,digit in enumerate(s):
            if digit in ['+','-'] and flag == 0: 
                if digit == '-': 
                    sign = -1
                # elif digit == '+': 
                #     sign = 1
                flag = 1
            if digit.isdigit():
                num = int(digit) + num*10
                # flag = 1
            else: break
        
        if "+-" in s: return 0
        if "-+" in s: return 0
        num *= sign

        if num < -2**31: return -2**31
        elif num > 2**31 -1: return 2**31 -1
        else: return num