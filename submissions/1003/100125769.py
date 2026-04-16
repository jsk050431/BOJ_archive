import sys
input = sys.stdin.readline
from collections import deque

for _ in range(int(input())):
    num = int(input())

    if num == 0:
        print("1 0")
    elif num == 1:
        print("0 1")
    else:
        arr = deque([ [1,0], [0,1] ])
        for i in range(num-1):
            arr.append([ arr[i][0]+arr[i+1][0], arr[i][1]+arr[i+1][1] ])
        print(" ".join(map(str,arr[num])))