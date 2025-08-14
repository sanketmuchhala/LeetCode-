class Solution(object):
    def setZeroes(self,matrix):
        i0,j0 = [],[]
        # for z in range(len(matrix)):
        #     print(matrix[z],end='\n')
        for i in range (len(matrix)):
            for j in range (len(matrix[0])):
                if matrix[i][j] == 0:
                    i0.append(i)
                    j0.append(j)
        # print(i0,j0)
        for k in range (len(i0)):
            #set row to 0
            for j in range (len(matrix[0])):
                 matrix[i0[k]][j] = 0
            for i in range (len(matrix)):
                matrix[i][j0[k]] = 0
        # print('\n\n\n')
        for z in range(len(matrix)):
            print(matrix[z],end='\n')