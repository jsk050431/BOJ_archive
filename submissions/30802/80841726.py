n = int(input())
size = list(map(int, input().split()))
t,p = map(int, input().split())

n1 = 0
for i in size:
  if i%5 == 0:
    i -= 5
  n1 += i//t +1

print(n1)
print(n//p, n%p)