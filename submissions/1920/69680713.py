n = int(input())
a = set(input().split())
m = int(input())
b = list(input().split())

for i in range(m):
  if b[i] in a:
    print('1')
  else:
    print('0')