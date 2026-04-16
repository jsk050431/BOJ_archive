a = {}
for i in range(int(input())):
  n = int(input())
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