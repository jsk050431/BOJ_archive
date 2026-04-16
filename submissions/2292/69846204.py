n = int(input())
a = 1
i = 1
go = 1

if n == 1:
  print('1')
  go = 0

while go == 1:
  a += 6*i
  if n <= a:
    print(i+1)
    break
  i += 1