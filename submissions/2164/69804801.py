import math
n = int(input())
a = 1
d = 1
odd = 0
z = 0

while n != 1:
  if z == 1:
    z = 0
    odd += 1
  elif n%2 == 0:
    pass
  else:
    z = 1   

  if odd%2 == 0:
    a = a*2
    d = d*2
    n = math.floor(n/2)
  else:
    d = d*2
    n = round(n/2)

print(a)