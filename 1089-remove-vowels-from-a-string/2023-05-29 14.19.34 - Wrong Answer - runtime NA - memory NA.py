class Solution:
    def removeVowels(self, s: str) -> str:
        vowels = {'a','e','i','o','u'}
        for letter in s:
            if letter in vowels:
                letter = ""
        return s