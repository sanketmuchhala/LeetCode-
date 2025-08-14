class Solution(object):
    def firstPalindrome(self, words):

        def checkPalindrome(string):
            return string == string[::-1]

        for x in words:
            if checkPalindrome(x): return x
            else: return ""