class Solution:
    def removeVowels(self, s: str) -> str:
        output = ""
        for letter in s:
            if letter in {'a','e','i','o','u'}:
                letter = ""
            output+=letter
        return output