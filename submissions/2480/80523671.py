a,b,c = map(int, input().split())
    
if a == b == c:
    print(10000+a[0]*1000)
elif a!=b and b!=c and a!=c:
    print(max(a)*100)
elif a == b or a == c:
    print(1000+a[0]*100)
elif b == c:
    print(1000+a[1]*100)