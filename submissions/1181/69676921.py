#1181
# import sys
# input = sys.stdin.readline

n = int(input())
a = []

for i in range(50):
  a.append([])

for i in range(n):
  word = input()
  if word not in a[len(word)-1]:
    a[len(word)-1].append(word)

for i in range(50):
  a[i].sort()
  for j in range(len(a[i])):
    print(a[i][j])