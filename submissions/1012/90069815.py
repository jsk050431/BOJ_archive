from collections import deque
import sys
input = sys.stdin.readline

testRepeat = int(input())
for i in range(testRepeat):
    x, y, numCabbage = map(int, input().split())

    location = [[0]*x for _ in range(y)]

    for j in range(numCabbage):
        loc_x, loc_y = map(int, input().split())
        location[loc_y][loc_x] = 1

    warmsNum = 0
    for _y in range(len(location)):
        for _x in range(len(location[_y])):

            if location[_y][_x] == 1:
                location[_y][_x] = 0
                warmsNum += 1
                dq = deque([[_x,_y]])
                while dq:
                    _x, _y = dq.popleft()

                    nearby = []
                    if _y != 0 and location[_y-1][_x] == 1:
                        nearby.append((_x, _y-1))
                    if _y != y-1 and location[_y+1][_x] == 1:
                        nearby.append((_x, _y+1))
                    if _x != 0 and location[_y][_x-1] == 1:
                        nearby.append((_x-1, _y))
                    if _x != x-1 and location[_y][_x+1] == 1:
                        nearby.append((_x+1, _y))

                    for k in nearby:
                        if location[k[1]][k[0]] == 1:
                            location[k[1]][k[0]] = 0
                            dq.append(k)
    print(warmsNum)