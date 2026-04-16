yn,xn = map(int, input().split())

a = []
b = ['B','W','B','W','B','W','B','W','W','B','W','B','W','B','W','B','B','W','B','W','B','W','B','W','W','B','W','B','W','B','W','B','B','W','B','W','B','W','B','W','W','B','W','B','W','B','W','B','B','W','B','W','B','W','B','W','W','B','W','B','W','B','W','B']
c = []
count2 = 100

for i in range(yn):
  a.append(input())

for i in range(yn-7):
  for j in range(xn-7):

    c = []
    for k in range(8):
      for m in range(8):
        # print(i,j,k,m)
        c.append(a[i+k][j+m])

    count = 0
    for n in range(len(c)):
      if b[n] != c[n]:
        count += 1
    if 64-count < count:
      count = 64-count
    if count < count2:
      count2 = count

print(count2)
