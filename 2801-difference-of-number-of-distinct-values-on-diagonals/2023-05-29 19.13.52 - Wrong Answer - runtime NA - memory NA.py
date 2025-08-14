class Solution:
    def differenceOfDistinctValues(self, grid: List[List[int]]) -> List[List[int]]:
            m, n = len(grid), len(grid[0])
            topLeft = [[0] * n for _ in range(m)]
            bottomRight = [[0] * n for _ in range(m)]

            for r in range(m):
                for c in range(n):
                    i, j = r, c
                    while i > 0 and j > 0 and grid[i][j] != grid[i-1][j-1]:
                        i -= 1
                        j -= 1
                    topLeft[r][c] = r - i + 1

            for r in range(m-1, -1, -1):
                for c in range(n-1, -1, -1):
                    i, j = r, c
                    while i < m-1 and j < n-1 and grid[i][j] != grid[i+1][j+1]:
                        i += 1
                        j += 1
                    bottomRight[r][c] = i - r + 1

            answer = [[0] * n for _ in range(m)]

            for r in range(m):
                for c in range(n):
                    answer[r][c] = abs(topLeft[r][c] - bottomRight[r][c])

            return answer




