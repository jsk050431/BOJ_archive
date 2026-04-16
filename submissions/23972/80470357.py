#23972
import math
k,n = map(int, input().split())
if n < 2:
    print(-1)
else:
    print(math.ceil(k/(n-1)+k))