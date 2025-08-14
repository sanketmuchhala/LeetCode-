class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        tmp = set(ransomNote)
        if set(magazine).issubset(set(ransomNote)):
            return True
        else: return False