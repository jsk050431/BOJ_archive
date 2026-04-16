#10040
n,m = map(int, input().split())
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