class Solution:
    def checkValidString(self, s: str) -> bool:
        low = high = 0
        for b in s:
            if b == '(': low+=1
            else: -1
            if b != ')': high+=1
            else: -1
            if high<low:
                return False
            low = max(low,0)
        return low == 0