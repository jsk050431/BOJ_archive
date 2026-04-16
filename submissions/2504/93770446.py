from collections import deque
dq = deque()

for i in input():

    if i == "(" or i == "[":
        dq.append(i)

    elif i == ")" and dq:
        popped = dq.pop()
        if popped == "(":
            dq.append(2)
        elif type(popped) == int:
            try:
                while dq[-1] != "(":
                    popped += dq.pop()
                dq.pop()
                dq.append(2*popped)
            except:
                print(0)
                exit()
        else:
            print(0)
            exit()

    elif i == "]" and dq:
        popped = dq.pop()
        if popped == "[":
            dq.append(3)
        elif type(popped) == int:
            try:
                while dq[-1] != "[":
                    popped += dq.pop()
                dq.pop()
                dq.append(3*popped)
            except:
                print(0)
                exit()
        else:
            print(0)
            exit()

    else:
        print(0)
        exit()

try:
    print(sum(dq))
except:
    print(0)