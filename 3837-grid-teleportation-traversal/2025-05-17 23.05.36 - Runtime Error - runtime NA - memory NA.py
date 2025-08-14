from collections import deque, defaultdict
from typing import List

class Solution:
    def minMoves(self, matrix: List[str]) -> int:
        m, n = len(matrix), len(matrix[0])
        dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
        portals = defaultdict(list)
        for i in range(m):
            for j in range(n):
                if matrix[i][j].isupper():
                    portals[matrix[i][j]].append((i, j))
    
        queue = deque()
        queue.append((0, 0, 0)) 
        visited = [[False]*n for _ in range(m)]
        visited[0][0] = True
        used_teleports = set()
    
        while queue:
            r, c, steps = queue.popleft()
            
            if r == m - 1 and c == n - 1:
                return steps
    
            ch = matrix[r][c]
            if cell.isupper() and cell not in used_teleports:
                for nr, nc in portals[cell]:
                    if not visited[nr][nc]:
                        visited[nr][nc] = True
                        queue.appendleft((nr, nc, steps))  # high priority for teleport
                used_teleports.add(cell)
    
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and not visited[nr][nc] and matrix[nr][nc] != '#':
                    visited[nr][nc] = True
                    queue.append((nr, nc, steps + 1))
    
        return -1
