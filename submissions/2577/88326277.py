num = 1
for i in range(3):
    num *= int(input())

num = str(num)

for j in range(10):
    print(num.count(str(j)))