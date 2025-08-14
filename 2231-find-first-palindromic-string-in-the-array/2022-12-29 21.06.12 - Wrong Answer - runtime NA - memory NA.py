class Solution(object):
    def firstPalindrome(self, words):
        for word in words:
            if word[0:] == word[:-1]: return word
            else: return ''