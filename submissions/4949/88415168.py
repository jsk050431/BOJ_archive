import sys
from collections import deque

while True:
    deq = deque()
    arr = sys.stdin.readline()

    if arr == '.\n':
        break

    for i in arr:

        if i=='(' or i=='[':
            deq.appendleft(i)
        
        if i==')':
            try:
                if deq[0]=='(':
                    deq.popleft()
                else:
                    break
            except:
                break

        if i==']':
            try:
                if deq[0]=='[':
                    deq.popleft()
                else:
                    break
            except:
                break
    
    if len(deq)==0:
        print('yes')
        continue
    print('no')