from collections import deque

n = int(input())
tower = list(map(int, input().split()))
stack = deque()
result = []

for i in range(n):
    while stack:
        if stack[-1][0] >= tower[i]:
            result.append(stack[-1][1])
            break
        else:
            stack.pop()
    if not(stack):
        result.append(0)
    stack.append((tower[i],i+1))

print(" ".join(map(str, result)))