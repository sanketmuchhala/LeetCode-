class Solution(object):
    def transpose(self, matrix):
        trans = [[0] * len(matrix) for i in range(len(matrix[0]))]
        for i in range(len(matrix[0])):
            for j in range(len(matrix)):
                trans[i][j] = matrix[j][i]
        return trans