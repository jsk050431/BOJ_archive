n = int(input())

divider = 2
while divider**2 <= n:
    if n % divider == 0:
        n //= divider
        print(divider)
    else:
        divider += 1

print(n)