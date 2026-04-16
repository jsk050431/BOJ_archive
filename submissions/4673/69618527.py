a = []
b = []

for i in range(1,10001):
  c = i
  for j in range(len(str(i))):
    c += int(str(i)[j])
  if c > 10000 or c in a:
    continue
  a.append(c)

for i in range(1,10001):
  b.append(i)


for i in range(len(a)):
  b.remove(a[i])

for i in range(len(b)):
  print(b[i])