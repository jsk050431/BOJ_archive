a,b,c = map(int, input().split())
num = [a,b,c]
isOdd = list(map(lambda x: x%2, num))
if 1 not in isOdd:
    print(a*b*c)
else:
    result = 1
    for i in range(3):
        if isOdd[i] == 1:
            result *= num[i]
    print(result)