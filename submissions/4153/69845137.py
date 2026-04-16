b = []
while True:
  a = list(map(int, input().split()))
  if a[0] == 0:
    break
  a.sort
  if a[0]**2 + a[1]**2 == a[2]**2:
    b.append('right')
  else:
    b.append('wrong')

for i in b:
  print(i)