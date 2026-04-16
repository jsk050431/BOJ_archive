n,k = map(int, input().split())
coin = []
count= 0

for i in range(n):
  coin.insert(0, int(input()))

for i in range(n):
  if k//coin[i] > 0:
    count += k//coin[i]
    k = k%coin[i]

print(count)