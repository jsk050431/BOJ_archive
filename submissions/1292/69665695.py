#1292
a = []
n = 1
k = 1
stop = 0

while True:
  for i in range(k):
    a.append(k)
    if n == 1000:
      stop = 1
      break
    n += 1
  k += 1
  if stop == 1:
    break

m,n = map(int, input().split())
b = a[m-1:n]
print(sum(b))