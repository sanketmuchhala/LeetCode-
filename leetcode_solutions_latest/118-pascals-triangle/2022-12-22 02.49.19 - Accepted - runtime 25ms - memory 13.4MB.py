class Solution(object):
    def generate(self, numRows):
    
        def fact(n):
            fact = 1
            for i in range(1, n + 1):
                fact *= i
            return fact
        
        def C(i,j):
            return(fact(i)//(fact(j)*fact(i-j)))

        pt = []
        for i in range(numRows):
            tmp = []
            for j in range(i+1):
                tmp.append(C(i,j))
    #             print(C(i,j),end=' ')
            pt.append(tmp)
        return pt