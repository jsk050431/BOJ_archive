import sys
n = int(input())
a = []

for i in range(n):
  a.append(list(map(int,sys.stdin.readline().strip().split())))

a.sort()

for i in a:
  i = list(map(str, i))
  print(' '.join(i))