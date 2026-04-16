N = int(input())
graph = []

for _ in range(N):
    graph.append(list(map(int, input().split())))

for i in range(N):
    via = graph[i]
    for j in range(N):
        target = graph[j]
        if i==j or target[i]==0:
            continue
        for k in range(N):
            if target[k] == 0 and via[k]==1:
                target[k] = 1

for result in graph:
    print(*result)