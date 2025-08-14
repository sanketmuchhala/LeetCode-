class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        s = set('abcdefghijklmnopqrstuvwxyz')
        return s.issubset(sentence)