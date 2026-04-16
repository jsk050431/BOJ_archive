a = []

for i in range(30):
  a.append(i+1)

for i in range(28):
  a.remove(int(input()))

a.sort()

print(a[0])
print(a[1])