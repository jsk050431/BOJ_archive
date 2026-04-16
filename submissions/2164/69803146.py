import math
n = int(input())
a = 1

while n != 1:
  n = math.floor(n/2)
  a = a*2
  
print(a)