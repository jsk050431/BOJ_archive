n = int(input())
f = 0

f = n//5
n = n%5

while n%3 != 0 and f>=1:
  f -= 1
  n += 5

if f == 0:
  print(-1)
else:
  print(f+n//3)