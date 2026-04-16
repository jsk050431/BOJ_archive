a = list(map(int, input().split()))

c1 = 0
c2 = 0
c3 = 0
if a[0] == a[1]:
    c1 = 1
if a[1] == a[2]:
    c2 = 1
if a[0] == a[2]:
    c3 = 1
    
if c1 == c2 == c3 == 1:
    print(10000+a[0]*1000)
elif c1 == c2 == c3 == 0:
    print(max(a)*100)
elif c1 == 1 or c3 == 1:
    print(1000+a[0]*100)
elif c2 == c3:
    print(1000+a[1]*100)