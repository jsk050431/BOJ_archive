import sys
n = int(input())
a = []

for i in range(n):
  word = sys.stdin.readline().strip()
  if word not in a:
    a.append(word)

a.sort()
a.sort(key=len)
for i in range(len(a)):
  print(a[i])