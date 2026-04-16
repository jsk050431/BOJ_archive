from collections import deque

n,k = map(int, input().split())
a = deque()
for i in range(n):
  a.append(i+1)

m = 0
b = []
while len(a) != 0:
  m += 1
  if m%k != 0:
    a.append(a.popleft())
  else:
    b.append(a.popleft())


print('<{}>'.format(', '.join(map(str, b))))