a = []

while True:
  b = input()
  if b == '0 0':
    break
  a.append(b)

for i in range(len(a)):
  c,d = map(int, a[i].split(' '))
  print(c+d)