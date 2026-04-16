code = list(input())
num1 = list(map(int, filter(lambda x: x != "*", code[::2])))
num2 = list(map(int, filter(lambda x: x != "*", code[1::2])))

if len(num1) != 7:
    mul = 1
else:
    mul = 3

sumNum = sum(num1) + sum(num2)*3
if sumNum%10 == 0:
    print(0)
else: 
    print(10-sumNum%10)