#1145
num = list(map(int, input().split()))
n = min(num)

k = 0
while k < 3:
  k = 0
  for i in num:
    if n%i == 0:
      k += 1
  n += 1
print(n-1)