class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        flag = "false"
        for i in range(1,n/3):
            if i**3 == n:
                flag = "true" 
        return flag 