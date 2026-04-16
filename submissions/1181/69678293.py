n = int(input())
a = []

for i in range(n):
  word = input()
  if word not in a:
    a.append(word)

a.sort()
a.sort(key=len)
for i in range(n):
  print(a[i])