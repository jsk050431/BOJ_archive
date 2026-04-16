n = int(input())
a = []
b = n

for i in range(n):
  a.append(input())

for i in range(len(a)):

  go = 0
  for j in range(len(a[i])-1):

    k = j+1
    while a[i][j] == a[i][k]:
      if k == len(a[i])-1:
        break
      k += 1

    if k+1 < len(a[i]):
      for m in range(k,len(a[i])):
        if a[i][j] == a[i][m]:
          b -= 1
          go = 1
          break

    if go == 1:
      break 

print(b)