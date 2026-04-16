from collections import deque

n = int(input())
tower = list(map(int, input().split()))
stack = deque()

for i in range(n):
    while stack:
        if stack[-1][0] >= tower[i]:
            print(stack[-1][1], end=" ")
            stack.append((tower[i],i+1))
            break
        else:
            stack.pop()
    if not(stack):
        print(0, end=" ")
        stack.append((tower[i],i+1))