n,m = map(int, input().split())
c = n
while n//m >= m:
    c += n//m
print(c)