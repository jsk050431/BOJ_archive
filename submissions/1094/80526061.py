g = int(input())
c = 1
len = 64

while len != g:
  if len//2 < g:
    g -= len//2
    c += 1
  else:
    len //= 2

print(c)