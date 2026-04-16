#1181
import sys
input = sys.stdin.readline

n = int(input())
a = []
b = []

for i in range(50):
  a.append([])

for i in range(n):
  word = input()
  if word not in a[len(word)-1]:
    a[len(word)-1].append(word)
    a[len(word)-1].sort()

for i in range(50):
  for j in range(len(a[i])):
    print(a[i][j])