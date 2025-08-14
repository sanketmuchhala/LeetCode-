class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        stop = word.find(ch)
        word = word[0:stop+1][::-1] + word[stop+1::]
        return word