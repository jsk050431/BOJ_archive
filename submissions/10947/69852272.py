from random import randint
a = []
for i in range(6):
  n = randint(1,45)  
  while n in a:
    n = randint(1,45)
  a.append(n)

for i in a:
  print(i,end=' ')