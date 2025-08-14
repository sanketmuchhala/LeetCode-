class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        if set(ransomNote) in set(magazine):
            return True
        else:
            return False