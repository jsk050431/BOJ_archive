#23972
import math
k,n = map(int, input().split())
if n < 2:
    print(-1)
else:
  if n*k%(n-1) == 0:
    print(n*k//(n-1))
  else:
    print(n*k//(n-1)+1)