from collections import deque
dq = deque()

def error():
    print(0)
    exit()

def close(ch_open, num):
    popped = dq.pop()
    if popped == ch_open:
        dq.append(num)
    elif isinstance(popped, int):
        try:
            while dq[-1] != ch_open:
                popped += dq.pop()
            dq.pop()
            dq.append(num*popped)
        except:
            error()
    else:
        error()

for i in input():
    if i == "(" or i == "[":
        dq.append(i)
    elif i == ")" and dq:
        close("(", 2)
    elif i == "]" and dq:
        close("[", 3)
    else:
        error()

try:
    print(sum(dq))
except:
    print(0)