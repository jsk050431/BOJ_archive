#1929
m,n = map(int, input().split())
if m == 1: m = 2
a = list(range(m,n+1))

for i in a:
  n = 2
  while i*n <= max(a):
    if i*n in a: a.remove(i*n)
    n += 1

for i in a:
  print(i)