from sys import exec_prefix
while True:
  try:
    a,b = map(int, input().split(' '))
    print(a+b)

  except:
    break