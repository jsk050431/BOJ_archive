a = list(map(str, range(1,3000000)))
b = []
for i in a:
  if '666' in i:
    b.append(i)
print(b[int(input())-1])