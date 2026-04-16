def f(x):
  v = 1
  if x == 0:
    return v
  else:
    while x != 1:
      v *= x
      x -= 1
    return v

a,b = map(int, input().split())
print(f(a)//(f(a-b)*f(b)))