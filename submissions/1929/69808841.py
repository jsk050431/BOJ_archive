#1929
m,n = map(int, input().split())
a = set(range(m,n+1))

a.discard(1)
for i in range(2,n+1):
  n = 2
  while i*n <= 1000000:
    a.discard(i*n)
    n += 1

for i in a:
  print(i)