class Solution:
    def diagonalSum(self, mat: List[List[int]]) -> int:
        s = 0
        for i in range(len(mat)):
            for j in range(len(mat)):
                if i == j:  
                    s += mat[i][j]
                    print('i == j:',mat[i][j],s)
                elif i + j == len(mat)-1:  
                    s += mat[i][j]
                    print('i + j == len(mat):',mat[i][j],s)
                elif i == j and i+j == len(mat)-1:   
                    s -= mat[i][j]
                    print('i == j and i+j == len(mat):',mat[i][j],s)
        return s