class Solution:
    def removeVowels(self, s: str) -> str:
        vowels = {'a','e','i','o','u'}
        output = ""
        for letter in s:
            if letter in vowels:
                letter = ""
            output.append(letter)
        return s