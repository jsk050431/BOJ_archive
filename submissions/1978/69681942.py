n = int(input())
a = set(range(2,1001))
b = list(map(int, input().split()))

for i in range(2,1001):
  m = 2
  k = 0
  while True:
    k = i*m
    if k > 1000:
      break
    a.discard(k)
    m += 1

p = 0
for i in range(n):
  if b[i] in a:
    p += 1
print(p)