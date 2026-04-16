n = input()

if n == '0':
    print(0)
elif int(n[1]) < 4:
    print(n[0], end='')
else:
    print(int(n[0])+1, end='')

for i in range(len(n)-1):
    print('0', end='')