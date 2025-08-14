class Solution:
    def commonChars(self, words: List[str]) -> List[str]:
        freq = collections.Counter(words[0]) # <- frequency of each character in first word
        for word in words[1:]:
            freq &= collections.Counter(word) # & <- returns minimum frequency for common elements
        return list(freq.elements())