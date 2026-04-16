from collections import deque
a = deque()

n = int(input())
for i in range(n):
  a.append(i+1)

for j in range(n-1):
  a.popleft()
  a.append(a.popleft())
print(a[0])