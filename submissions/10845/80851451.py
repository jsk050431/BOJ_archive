import sys
from collections import deque
a = deque()
for i in range(int(sys.stdin.readline())):
  com = sys.stdin.readline().split()

  if com[0] == 'push':
    a.append(com[1])

  elif com[0] == 'pop':
    try:
      print(a.popleft())
    except:
      print(-1)

  elif com[0] == 'size':
    print(len(a))

  elif com[0] == 'empty':
    if len(a) == 0:
      print(1)
    else:
      print(0)

  elif com[0] == 'front':
    try:
        print(a[0])
    except:
        print(-1)

  elif com[0] == 'back':
    try:
        print(a[len(a)-1])
    except:
        print(-1)
        