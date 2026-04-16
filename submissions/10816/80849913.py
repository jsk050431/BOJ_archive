n = int(input())
a = list(map(int, input().split()))
m = int(input())
b = list(map(int, input().split()))

a1 = {}
for i in a:
  if i in a1:
    a1[i] +=1
  else:
    a1[i] = 1

for j in b:
  if j in a1:
    print(a1[j], end = ' ')
  else:
    print(0, end = ' ')