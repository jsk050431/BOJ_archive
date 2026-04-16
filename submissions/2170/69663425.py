#2170

import sys
input = sys.stdin.readline
n = int(input())
a = []
b = []
c = []
k = 0
length = 0

for i in range(n):
  a.append(list(map(int, input().split())))
a.sort()

if a[0][0] == a[1][0]:
  b.append(a[0])
for i in range(n-1):
  if a[i][0] != a[i+1][0]:
    b.append(a[i])
    b.append(a[i+1])
if a[-2][0] == a[-1][0]:
  b.append(a[-1])

c.append(b[0])
for i in range(len(b)-1):
  if b[i][0] <= b[i+1][0] and b[i+1][1] <= b[i][1]:
    pass
  elif b[i+1][0] <= b[i][1]:
    del c[k][1]
    c[k].append(b[i+1][1])
  else:
    c.append(b[i+1])
    k += 1


for i in range(len(c)):
  length += c[i][1]-c[i][0]

print(length)