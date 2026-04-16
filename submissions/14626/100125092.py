code = list(input())
num1 = list(map(int, filter(lambda x: x != "*", code[::2])))
num2 = list(map(int, filter(lambda x: x != "*", code[1::2])))
sumNum = sum(num1) + sum(num2)*3

if sumNum%10 == 0:
    print(0)
elif len(num1) < 7:
    print((10-sumNum%10))
else:
    result = [0, 7, 4, 1, 8, 5, 2, 9, 6, 3]
    print(result[10-sumNum%10])