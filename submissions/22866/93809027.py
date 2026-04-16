from collections import deque

n = int(input())
building = list(map(int, input().split()))
count = [0]*100000
closeNum = [0]*100000
stack = deque()

for i in range(n):
    while stack and building[stack[-1]] <= building[i]:
        stack.pop()
    count[i] += len(stack)
    if len(stack) > 0:
        closeNum[i] = stack[-1]+1
    stack.append(i)

stack.clear()

for i in range(n-1,-1,-1):
    while stack and building[stack[-1]] <= building[i]:
        stack.pop()
    count[i] += len(stack)
    if len(stack) > 0 and ( closeNum[i] == 0 or stack[-1]-i < i-closeNum[i]+1 ):
        closeNum[i] = stack[-1]+1
    stack.append(i)

for i in range(n):
    if count[i] == 0:
        print(0)
    else:
        print(count[i], closeNum[i])