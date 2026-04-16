#1837
p,k = map(int, input().split())

d = 2
while True:
  if p%d == 0:
    pn = d
    break
  d += 1

if pn < k:
  print('BAD',pn)
else:
  print('GOOD')