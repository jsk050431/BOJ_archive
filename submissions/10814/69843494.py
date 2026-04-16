import sys
n = int(input())
a = []

for i in range(n):
  a.append(sys.stdin.readline().strip().split())

a.sort(key=lambda x:int(x[0]))

for i in a:
  print(' '.join(i))