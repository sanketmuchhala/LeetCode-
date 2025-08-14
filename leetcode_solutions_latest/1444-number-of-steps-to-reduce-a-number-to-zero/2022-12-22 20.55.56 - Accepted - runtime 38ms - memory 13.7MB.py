class Solution(object):
    def numberOfSteps(self, num):
        tmp = 0
        while num!=0:
            if num%2 == 0:
                num=num/2
                tmp+=1
            else:
                num=num-1
                tmp+=1
        return tmp