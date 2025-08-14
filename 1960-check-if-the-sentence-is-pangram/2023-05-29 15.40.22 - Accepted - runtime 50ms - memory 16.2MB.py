import string

class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        s = set(string.ascii_lowercase)
        return s.issubset(sentence)