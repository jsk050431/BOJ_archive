#1145
import math

num = list(map(int, input().split()))
n = []
nn = []
lcm = []

for i in num:
  n = num[:]
  n.remove(i)
  for j in n:
    nn = n[:]
    nn.remove(j)
    lcm.append(math.lcm(nn[0],nn[1],nn[2]))

print(min(lcm))