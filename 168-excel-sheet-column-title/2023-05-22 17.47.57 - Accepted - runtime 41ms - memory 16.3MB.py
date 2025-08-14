class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        title = ""
        while columnNumber > 0:
            columnNumber -= 1
            remainder = columnNumber % 26
            title += chr(remainder + ord('A'))
            columnNumber //= 26
        
        return title[::-1]
        