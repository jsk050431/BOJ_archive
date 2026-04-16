n = int(input())
a = []
b = []

for i in range(n):
  a.append(input())

for i in range(len(a[0])):
  c = a[0][i]
  same = 1
  for j in range(n):
    if a[j][i] != c:
      same = 0
      continue
  if same == 1:
    b.append(c)
  else:
    b.append('?')

for i in range(len(b)):
  print(b[i], end='')