#10250
n = int(input())
for i in range(n):
  h,w,n = map(int, input().split())

  a = str(n%h)
  if a == '0':
    a = str(h)

  b = str(n//h +1)
  if int(b)//10 == 0:
    b = '0'+b

  print(a+b)