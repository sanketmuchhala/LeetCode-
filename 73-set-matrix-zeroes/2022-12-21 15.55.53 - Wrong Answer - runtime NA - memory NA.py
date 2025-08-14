class Solution(object):
    def setZeroes(self, matrix):
        for i in range (len(matrix)):
            for j in range (len(matrix[0])):
                if matrix[i][j] == 0:
                    i0 = i
                    j0 = j
        #set row to 0
        for j in range (len(matrix[0])):
             matrix[i0][j] = 0
        for i in range (len(matrix)):
            matrix[i][j0] = 0
        return matrix