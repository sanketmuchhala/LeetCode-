class Solution:
    def mostWordsFound(self, sentences: List[str]) -> int:
        word_count = []
        for sentence in sentences:
            word_count.append(len(sentence.split()))
        return max(word_count)