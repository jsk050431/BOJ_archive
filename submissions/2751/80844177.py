import sys
n = int(sys.stdin.readline())
a = set([])
for i in range(n):
  a.add(int(sys.stdin.readline()))

for j in range (n):
  num = min(a)
  print(num)
  a.remove(num)