#10040
import sys
n,m = map(int, sys.stdin.readline().split())
a = []
b = []
for i in range(n):
    a.append(int(input()))
for j in range(m):
    b.append(int(input()))
    
c = []
for k in b:
    for m in range(len(a)):
        if k >= a[m]:
            c.append(m)
print(c.index(max(c, key=c.count))+1)