from heapq import heappush, heappop
import math
import sys
input = sys.stdin.readline
cityNum = int(input())
busNum = int(input())
graph = [[] for _ in range(cityNum+1)]

for _ in range(busNum):
    start, end, cost = map(int, input().split())
    graph[start].append((end, cost))

startCity, endCity = map(int, input().split())
costList = [math.inf]*(cityNum+1)
costList[startCity] = 0
visited = [0]*(cityNum+1)
heap = [(0, startCity)]

while heap:
    cost, target = heappop(heap)
    if visited[target]:
        continue
    visited[target] = 1

    for target2, cost2 in graph[target]: 
        newcost = cost + cost2
        if newcost < costList[target2]:
            costList[target2] = newcost
            heappush(heap, (newcost, target2))
    
print(costList[endCity])