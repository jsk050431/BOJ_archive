from collections import deque

n = int(input())
arr = list(map(int, input().split()))
stack = deque()
result = [-1]*n

for i in range(n):
    while stack and arr[i] > arr[stack[-1]]:
        result[stack[-1]] = arr[i]
        stack.pop()
    stack.append(i)

print(" ".join(map(str, result)))