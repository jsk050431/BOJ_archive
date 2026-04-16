#1010
def f(x):
  v = 1
  if x == 0:
    return v
  else:
    while x != 1:
      v *= x
      x -= 1
    return v

for i in range(int(input())):
  a,b = map(int, input().split())
  print(f(b)//(f(b-a)*f(a)))