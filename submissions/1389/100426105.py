user, rel = map(int, input().split())
graph = [[0]*(rel+1) for _ in range(user+1)]

for i in range(rel):
    user1, user2 = map(int, input().split())
    graph[user1][user2] = 1
    graph[user2][user1] = 1

for i in range(1, user+1):
    via = graph[i]
    for j in range(1, user+1):
        if i == j or not graph[j][i]:
            continue
        for k in range(1, user+1):
            if not graph[j][k] and graph[i][k]:
                graph[j][k] = graph[i][k]+1

result = list(map(sum, graph))
print(result.index(min(result[1:])))