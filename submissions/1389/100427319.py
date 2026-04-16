user, rel = map(int, input().split())
graph = [[float("inf")]*(user+1) for _ in range(user+1)]

for i in range(rel):
    user1, user2 = map(int, input().split())
    graph[user1][user2] = 1
    graph[user2][user1] = 1

for i in range(1, user+1):
    for j in range(1, user+1):
        if i == j or not graph[j][i]:
            continue
        for k in range(1, user+1):
            if j != k and graph[i][k]:
                graph[j][k] = min(graph[j][k], graph[j][i]+graph[i][k])

for i in range(1, user+1):
    graph[i][i] = 0

result = list(map(lambda x: sum(x[1:]), graph[1:]))
print(result.index(min(result))+1)