import math as m
class Solution:
    def judgeSquareSum(self, c: int) -> bool:
        root = m.sqrt(c)
        if int(root) == root :   return True

        l, r = 1, int(root)+1
        while l <= r:
            if l**2 + r**2 == c:    return True 
            elif l**2 + r**2 > c:   r -= 1
            else: l+=1
        return False