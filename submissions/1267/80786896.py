y = 0
m = 0
input()
call = list(map(int, input().split()))
for i in call:
    y += (i//30 +1)*10
    m += (i//60 +1)*15
    
if y < m:
    print('Y {}'.format(y))
elif y > m:
    print('M {}'.format(m))
else:
    print('Y M {}'.format(y))