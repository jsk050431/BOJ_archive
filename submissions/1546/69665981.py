#1546
n = int(input())
a = list(map(float, input().split()))
m = max(a)

for i in range(n):
  a[i] = a[i]/m*100

print(sum(a)/n)