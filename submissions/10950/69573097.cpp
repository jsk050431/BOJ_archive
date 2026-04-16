a = []
n = int(input())

for i in range (n):
  a.append(input())

for i in range (n):
  b,c = map(int, a[i].split(' '))
  print(b+c)