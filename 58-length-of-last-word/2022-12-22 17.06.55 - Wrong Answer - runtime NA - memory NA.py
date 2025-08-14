class Solution(object):
    def lengthOfLastWord(self, s):
        if s[-1]==' ': s = "".join(s.rstrip())
        p = len(s)-1
        s=s[::-1]
        length = 0
        while p >= 0 and s[p] != ' ':
            p -= 1
            length += 1
        return length