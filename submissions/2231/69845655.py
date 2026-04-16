a = int(input())
n = 1

while True:
  b = 0
  for i in str(n):
    b += int(i)
  b += n
  if a == b:
    break
  if n == a:
    n = 0
    break
  n += 1

print(n)