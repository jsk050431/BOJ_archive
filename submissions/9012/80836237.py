for i in range(int(input())):
  a = input()
  b = 0
  c = 0
  n = 0
  for j in a:
    if j == '(':
      b += 1
    else:
      c += 1
    if b < c:
      n = 1
      break

  if b != c or n == 1:
    print('NO')
  else:
    print('YES')