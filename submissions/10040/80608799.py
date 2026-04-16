#10040
import sys
n,m = map(int, sys.stdin.readline().split())
a = []
b = []
for i in range(n):
    a.append(int(sys.stdin.readline()))
for j in range(m):
    b.append(int(sys.stdin.readline()))
    
c = []
for k in b:
    for m in range(len(a)):
        if k >= a[m]:
            c.append(m)
            break
print(c.index(max(c, key=c.count))+1)