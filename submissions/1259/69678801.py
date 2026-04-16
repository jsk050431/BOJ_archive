import sys
num = 1

while num != 0:
  num = int(sys.stdin.readline().strip())
  num2 = 0
  if num == 0:
    break
  for i in range(len(str(num))):
    num2 += int(str(num)[i])*(10**i)
  if num == num2:
    print('yes')
  else:
    print('no')