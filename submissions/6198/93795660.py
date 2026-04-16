from collections import deque
import sys
input = sys.stdin.readline

n = int(input())
building = deque()
for i in range(n):
    building.appendleft(int(input()))

stack = deque()
result = []
for i in range(n):
    while stack and building[i] >= stack[-1][0]:
        stack.pop()
    if stack:
        result.append(i-stack[-1][1]-1)
    else:
        result.append(i)
    stack.append((building[i],i))

print(sum(result))