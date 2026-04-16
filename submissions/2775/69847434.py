repeat = int(input())

for m in range(repeat):
  
  k = int(input())
  n = int(input())
  a = []
  b = []
  for i in range(n):
    b.append(i+1)
  a.append(b)

  for i in range(k):
    b = []
    c = 0
    for j in a[i]:
      c += j
      b.append(c)
    a.append(b)

  print(a[k][n-1])