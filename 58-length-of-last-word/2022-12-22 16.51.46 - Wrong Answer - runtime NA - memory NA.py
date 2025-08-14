class Solution(object):
    def lengthOfLastWord(self, s):
        #     print(len(s))
        if s[-1]==' ': s = "".join(s.rstrip())
    #     print(len(s))
        s=s[::-1]
        tmp = ''
        for x in s:
    #         print('tmp:',tmp)
    #         print('x:',x)
            tmp+=x
            if x == ' ':
                break
        return len(tmp)-1