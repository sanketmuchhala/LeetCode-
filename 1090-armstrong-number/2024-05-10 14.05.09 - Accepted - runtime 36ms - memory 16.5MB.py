class Solution:
    def isArmstrong(self, n: int) -> bool:
        l = [int(i) for i in str(n)]
        pow = len(l)
        l = [i**pow for i in l]
        return n==sum(l)