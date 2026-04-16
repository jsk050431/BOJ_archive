n,m = map(int, input().split())
c = n + n//m

a = n//m
while a >= m:
    c += a//m
    a = a//m
print(c)