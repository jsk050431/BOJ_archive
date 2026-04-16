int n = int(input())

if n == 0:
    print(0)
    exit()
    
int result = 1
for i in range(1,n+1):
    result *= i
print(result)