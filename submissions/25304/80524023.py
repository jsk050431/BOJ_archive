s = int(input())
n = int(input())
s1 = 0
for i in range(n):
    a,b = map(int,input().split())
    s1 += a*b
if s == s1:
    print('Yes')
else:
    print('No')