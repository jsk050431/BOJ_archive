n = int(input())
a = 1
i = 0

while True:
  a += 6*i
  if n <= a:
    print(i+1)
    break
  i += 1