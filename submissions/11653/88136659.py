n = int(input())
factor = []

divider = 2
while n != 1:
    if n%divider == 0:
        n /= divider
        factor.append(divider)
    else:
        divider += 1

for i in factor:
    print(i)