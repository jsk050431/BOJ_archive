#1009
n = int(input())
for i in range(n):
  a,b = map(int, input().split())

  p = []
  num = 1
  r = 1
  while True:
    num = (num*a)%10
    p.append(num)
    b -= 1
    if b == 0:
      if num == 0:
        print(10)
      else:
        print(num)
      break

    if r != 1 and num == p[0]:
      del p[len(p)-1]
      nn = p[b%len(p)]
      if nn == 0:
        print(10)
      else:
        print(nn)
      break

    r += 1