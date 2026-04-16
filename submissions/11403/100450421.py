N = int(input())
graph = []

for _ in range(N):
    graph.append(list(map(int, input().split())))

for i in range(N):
    for j in range(N):
        if i==j or graph[j][i]==0:
            continue
        for k in range(N):
            if graph[j][k] == 0 and graph[i][k]==1:
                graph[j][k] = 1

for result in graph:
    print(*result)