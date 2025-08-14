class Solution(object):
    def lengthOfLastWord(self, s):
        if s[-1]==' ': s = "".join(s.rstrip())
        tmp = ''
        for x in s:
            tmp+=x
            if x == ' ':
                break
        return len(tmp)-1