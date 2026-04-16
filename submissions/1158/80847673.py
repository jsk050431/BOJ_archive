from collections import deque

n,k = map(int, input().split())
a = deque()
for i in range(n):
    a.append(i+1)

b = []
for j in range(n):
  a.rotate(-(k-1))
  b.append(a.popleft())

print('<{}>'.format(', '.join(map(str, b))))