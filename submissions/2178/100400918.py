import sys
input = sys.stdin.readline
from collections import deque

n,m = map(int, input().split())
graph = [list(map(int, input().strip())) for _ in range(n)]
visited = [[0]*m for _ in range(n)]

move = [(-1,0),(0,-1),(1,0),(0,1)]
queue = deque([(0,0)])
visited[0][0] = 1

while queue:
    r, c = queue.popleft()
    if (r, c) == (n-1, m-1):
        print(visited[r][c])
        break
    for dr, dc in move:
        nr = r + dr
        nc = c + dc
        if 0 <= nr <= n-1 and 0 <= nc <= m-1 and graph[nr][nc] and not visited[nr][nc]:
            queue.append((nr, nc))
            visited[nr][nc] = visited[r][c] + 1
