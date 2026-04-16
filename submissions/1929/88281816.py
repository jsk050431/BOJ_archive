m,n = map(int, input().split())
list = list(range(m,n+1))

for i in list:
    
    if i == 1:
        continue

    div = 2
    prime = True
    
    while div**2 <= i:
        if i%div == 0:
            prime = False
            break
        div += 1

    if prime:
        print(i)