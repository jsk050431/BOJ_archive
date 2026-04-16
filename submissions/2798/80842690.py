n,m = map(int, input().split())
a = list(map(int, input().split()))
b = []
for i in range(n-2):
  for j in range(i+1,n-1):
    for k in range(j+1,n):
      b.append(a[i]+a[j]+a[k])
b.sort(reverse=True)

for p in b:
  if p <= m:
    print(p)
    break