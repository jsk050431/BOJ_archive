import sys
min, max = map(int, sys.stdin.readline().split())
a = 2
cor = 1
num = []

for i in range(min, max+1):
  while i >= a**2:
    if i%(a**2) == 0:
      cor = 0
      break
    a += 1
  if cor == 1:
    num.append(i)
  else:
    cor = 1
  a = 2

print(len(num))    