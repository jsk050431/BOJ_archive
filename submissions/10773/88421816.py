from collections import deque
deq = deque()

for i in range(int(input())):
    num = int(input())

    if num == 0:
        deq.pop()
    else:
        deq.append(num)

print(sum(deq))