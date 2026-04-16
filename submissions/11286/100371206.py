from heapq import heappush, heappop
import sys
input = sys.stdin.readline

heap = []

for i in range(int(input())):
    num = int(input())
    if num == 0:
        if heap:
            popNum, sign = heappop(heap)
            print(popNum*sign)
        else:
            print(0)
    elif num > 0:
        heappush(heap, (num,1))
    else:
        heappush(heap, (-1*num,-1))