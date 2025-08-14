class Solution:
    def removeTrailingZeros(self, num: str) -> str:
        i = len(num) - 1  # Start from the rightmost character
        while i >= 0 and num[i] == '0':
            i -= 1  # Move to the left if the character is '0'
        return num[:i+1]  # Slice the string to remove trailing zeros