class Solution:
    def minCost(self, grid: List[List[int]]) -> int:
        direct = [[], [0, 1], [0, -1], [1, 0], [-1, 0]]
        m, n = len(grid), len(grid[0])
        min_cost = [[inf]*n for _ in range(m)]
        min_cost[0][0] = 0
        que = deque([(0, 0, 0)])
        while que:
            cost, i, j = que.popleft()
            if i == m-1 and j == n-1:
                return cost
            if cost == min_cost[i][j]:
                for d in range(1, 5):
                    ii = i + direct[d][0]
                    jj = j + direct[d][1]
                    new_cost = cost + (grid[i][j] != d)
                    if 0 <= ii < m and 0 <= jj < n and new_cost < min_cost[ii][jj]:
                        if d == grid[i][j]:
                            que.appendleft((new_cost, ii, jj))
                        else:
                            que.append((new_cost, ii, jj))
                        min_cost[ii][jj] = new_cost
        return -1   