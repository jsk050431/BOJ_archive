input()
num = input()

n = 0
result = 0
for i in num:
    result += (ord(i)-ord('a')+1)*31**n
    n += 1
    
print(result % 1234567891)