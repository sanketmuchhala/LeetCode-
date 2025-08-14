class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        stop = 0
        stop = word.find(ch)
        reverse = word[0:stop+1]
        word = reverse[::-1] + word[stop+1::]
        return word