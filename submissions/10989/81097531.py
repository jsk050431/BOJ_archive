import sys
a = {}
for i in range(int(sys.stdin.readline())):
  n = int(sys.stdin.readline())
  if n in a:
    a[n] += 1
  else:
    a[n] = 1

while a:
  num = min(a)
  t = a[min(a)]
  del(a[num])
  for j in range(t):
    print(num)