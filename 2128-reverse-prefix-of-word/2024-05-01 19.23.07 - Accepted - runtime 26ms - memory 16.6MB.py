class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        if ch not in word: return word
        stop = word.find(ch)
        return word[0:stop+1][::-1] + word[stop+1::]