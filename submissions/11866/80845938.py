n,k = map(int, input().split())
a = []
for i in range(n):
  a.append(i+1)

m = 0
b = []
while len(a) != 0:
  m += 1
  if m%3 != 0:
    a.append(a[0])
  else:
    b.append(a[0])
  del(a[0])

print('<', end ='')
for j in range(n-1):
  print(b[j], end=', ')
print('{}>'.format(b[n-1]))