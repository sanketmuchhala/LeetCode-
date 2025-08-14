from collections import deque, defaultdict
from typing import List, Tuple

class Solution:
    def minMoves(self, matrix: List[str]) -> int:
        m,n = len(matrix), len(matrix[0])
        dirs = [(0,1), (1,0), (-1,0), (0,-1)]

        portals = defaultdict(list)
        for i in range(m):
            for j in range(n):
                ch = matrix[i][j]
                if ch.isupper():
                    portals[ch].append((i, j))

        queue = deque()
        visited = [[False]*n for _ in range(m)]
        used_teleports = set()
    
        queue.append((0, 0, 0))  # row, col, steps
        visited[0][0] = True
    
        while queue:
            r, c, steps = queue.popleft()
    
            # Goal check
            if r == m - 1 and c == n - 1:
                return steps
    
            # Regular BFS move
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and not visited[nr][nc] and matrix[nr][nc] != '#':
                    visited[nr][nc] = True
                    queue.append((nr, nc, steps + 1))
    
            # Teleportation
            ch = matrix[r][c]
            if ch.isupper() and ch not in used_teleports:
                for tr, tc in portals[ch]:
                    if not visited[tr][tc]:
                        visited[tr][tc] = True
                        queue.append((tr, tc, steps))  # teleport is free
                used_teleports.add(ch)
    
        return -1