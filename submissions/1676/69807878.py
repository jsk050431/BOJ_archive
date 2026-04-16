n = int(input())
a = 1

for i in range(n,0,-1):
  a = a*i

a = str(a)
count = 0
for i in range(len(a)-1,-1,-1):
  if a[i] == '0':
    count += 1
  else:
    break

print(count)