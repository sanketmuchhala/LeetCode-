class Solution:
    def findWords(self, words: List[str]) -> List[str]:
        keyboard = {
            1: set("qwertyuiop"),
            2: set("asdfghjkl"),
            3: set("zxcvbnm")
        }

        res = []
        for word in words:
            word = word.lower()
            row = None
            for key, value in keyboard.items():
                if word[0] in value:
                    row = key
                    break
                if row is not None and all(char in keyboard[row] for chat in word):
                    result.append(word)

        return res
