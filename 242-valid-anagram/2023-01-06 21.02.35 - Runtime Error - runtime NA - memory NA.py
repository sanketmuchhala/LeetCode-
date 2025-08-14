class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        d1,d2 = {},{}
        for x in s:
            d1[x]+=1
        for y in t:
            d2[y]+=1
        return d1==d2
