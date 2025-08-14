class Solution(object):
    def getRow(self, numRows):
        def fact(n):
            fact = 1
            for i in range(1, n + 1):
                fact *= i
            return fact
    
        def C(i,j):
            return(fact(i)//(fact(j)*fact(i-j)))

        tmp = []
        i = numRows
        for j in range(i+1):
            tmp.append(C(i,j))
        return tmp