from collections import deque

user, rel = map(int, input().split())
graph = [deque() for _ in range(user+1)]

for i in range(rel):
    user1, user2 = map(int, input().split())
    graph[user1].append(user2)
    graph[user2].append(user1)

result = [[0]*(user+1) for _ in range(user+1)]

for start in range(1, user+1):
    for end in range(1, user+1):
        if start == end:
            continue
        dq = deque(graph[start])
        visited = [0]*(user+1)
        count = 0
        while dq:
            count += 1
            for _ in range(len(dq)):
                target = dq.popleft()
                if target == end:
                    result[start][end] = count
                    dq = deque()
                    break
                if not visited[target]:
                    dq.extend(graph[target])
                    visited[target] = 1

result = list(map(sum, result[1:]))
print(result.index(min(result))+1)
