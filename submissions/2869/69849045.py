a,b,v = map(int, input().split())
h = 0
n = (v-a)//(a-b)

while True:
  if(a-b)*n + a >= v:
    print(n+1)
    break
  n += 1