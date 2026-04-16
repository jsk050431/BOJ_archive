from collections import deque

user, rel = map(int, input().split())
graph = [[] for _ in range(user+1)]

for i in range(rel):
    u1, u2 = map(int, input().split())
    graph[u1].append(u2)
    graph[u2].append(u1)

result = [0]*(user+1)

for start in range(1, user+1):
    dist = [-1]*(user+1)
    dist[start] = 0
    dq = deque([start])
    while dq:
        cur = dq.popleft()
        for target in graph[cur]:
            if dist[target] == -1:
                dq.append(target)
                dist[target] = dist[cur]+1
    result[start] = sum(dist[1:])

print(result.index(min(result[1:])))
