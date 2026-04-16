n,k = map(int, input().split())
coin = []
count= 0

for i in range(n):
  coin.insert(0, int(input()))

for i in range(n):
  while k-coin[i] >= 0:
    k -= coin[i]
    count += 1

print(count)