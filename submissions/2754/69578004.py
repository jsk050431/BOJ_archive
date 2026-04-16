a = input()
b = 0

if a[0] == 'A':
  b = 4.0
elif a[0] == 'B':
  b = 3.0
elif a[0] == 'C':
  b = 2.0
elif a[0] == 'D':
  b = 1.0
elif a == 'F':
  b = 0.0

if a != 'F':
  if a[1] == '+':
    b += 0.3
  elif a[1] == '-':
    b -= 0.3

print(b)