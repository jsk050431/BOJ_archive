#10250
n = int(input())
for i in range(n):
  h,w,n = map(int, input().split())

  a = str(n%h)
  if a == '0':
    a = str(h)

  if n%h == 0:
    b = str(n//h)
  else:
    b = str(n//h +1)
  if int(b)//10 == 0:
    b = '0'+b

  print(a+b)