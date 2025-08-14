class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        if set(ransomNote) is set(magazine):
            return True
        else:
            return False