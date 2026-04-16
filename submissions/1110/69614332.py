a = int(input())
b = -1
n = 0
lock = 0

while a != b:
  if lock == 0:
    b = a
    lock = 1
  if b < 10:
    b = b*10 + b
  else:
    b = (b%10)*10 + ((b%10)+(b//10))%10
  n += 1

print(n)