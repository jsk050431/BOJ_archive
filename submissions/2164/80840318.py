a = []
n = int(input())
for i in range(n):
  a.append(i+1)

for j in range(n-1):
  a.append(a[1])
  del(a[0:2])
print(a[0])