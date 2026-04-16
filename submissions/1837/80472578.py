#1837
p,k = map(int, input().split())
good = 0

d = 2
while True:
  if d == k:
    pn = k
    break
  elif p%d == 0:
    pn = d
    break
  d += 1

if pn < k:
  print('BAD',pn)
else:
  print('GOOD')