import sys
input = sys.stdin.readline
from collections import deque

n,m = map(int, input().split())
graph = []
visited = [[0]*m for _ in range(n)]

for i in range(n):
    graph.append(list(map(int, input().strip())))

queue = deque([(1,1)])
visited[0][0] = 1
step = 0
while queue:
    step += 1
    for i in range(len(queue)):
        target = queue.popleft()
        t_row, t_col = target
        move = [(-1,0),(0,-1),(1,0),(0,1)]
        for nextMove in move:
            next_row = t_row + nextMove[0]
            next_col = t_col + nextMove[1]
            if 0 < next_row <= n and 0 < next_col <= m and graph[next_row-1][next_col-1] and not visited[next_row-1][next_col-1]:
                nextTarget = (next_row, next_col)
                if nextTarget == (n, m):
                    print(step+1)
                    exit()
                queue.append(nextTarget)
                visited[next_row-1][next_col-1] = 1
