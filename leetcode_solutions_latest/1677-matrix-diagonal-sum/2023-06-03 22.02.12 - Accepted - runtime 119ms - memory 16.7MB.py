class Solution:
    def diagonalSum(self, mat: List[List[int]]) -> int:
        diagonal_sum = 0
        size = len(mat)
        
        for i in range(size):
            diagonal_sum += mat[i][i]  # Add elements from the main diagonal
            diagonal_sum += mat[i][size - 1 - i]  # Add elements from the secondary diagonal
        
        if size % 2 != 0:  # Subtract the center element if the size is odd
            diagonal_sum -= mat[size // 2][size // 2]
        
        return diagonal_sum
