#1193
x = int(input())
k = 1
a = 0
n = 0
while True:
  n += 1
  a += k
  k += 1
  if x <= a:
    break

if n%2 == 1:
  print('{}/{}'.format(1+(a-x), n-(a-x)))
else:
  print('{}/{}'.format(n-(a-x), 1+(a-x)))