class Solution(object):
    def lengthOfLastWord(self, s):
        tmp = ''
        for x in s:
            tmp+=x
            if x == ' ':
                break
        return len(tmp)-1