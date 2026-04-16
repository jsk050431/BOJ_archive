from collections import deque

n = int(input())
arr = list(map(int, input().split()))
count = [0]*1000001
for i in arr:
    count[i] += 1

result = [-1]*n
stack = deque()
for i in range(n):
    while stack and count[arr[stack[-1]]] < count[arr[i]]:
        result[stack[-1]] = arr[i]
        stack.pop()
    stack.append(i)

print(" ".join(map(str, result)))