a = int(input())
b = list(map(int, input().split(' ')))
c = int(input())
n = 0

for i in range(a):
  if b[i] == c:
    n += 1

print(n)