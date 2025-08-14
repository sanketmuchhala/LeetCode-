class Solution:
    def maxIncreasingCells(self, mat: List[List[int]]) -> int:
        m, n = len(mat), len(mat[0])
        dp = [[0] * n for _ in range(m)]

        def dfs(i, j):
            if dp[i][j] > 0:
                return dp[i][j]

            dp[i][j] = 1
            current_val = mat[i][j]

            for ni in range(i+1, m):
                if mat[ni][j] > current_val:
                    dp[i][j] = max(dp[i][j], 1 + dfs(ni, j))

            for nj in range(j+1, n):
                if mat[i][nj] > current_val:
                    dp[i][j] = max(dp[i][j], 1 + dfs(i, nj))

            return dp[i][j]

        max_cells = 0
        for i in range(m):
            for j in range(n):
                max_cells = max(max_cells, dfs(i, j))

        return max_cells