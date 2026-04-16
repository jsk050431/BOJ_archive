yn,xn = map(int, input().split())
g = []
xg = 0
yg = 0

for i in range(yn):
  a = input()
  b = []
  for j in range(xn):
    b.append(a[j])
  g.append(b)

for i in range(yn):
  ok = 0
  for j in range(xn):
    if g[i][j] == 'X':
      ok = 1
  if ok == 0:
    yg += 1

for i in range(xn):
  ok = 0
  for j in range(yn):
    if g[j][i] == 'X':
      ok = 1
  if ok == 0:
    xg += 1

if xg >= yg:
  print(xg)
else:
  print(yg)