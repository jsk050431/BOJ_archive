n = int(input())
list1 = sorted(list(map(int, input().split())))
m = int(input())
list2 = list(map(int, input().split()))


for i in list2:

    next_card = False
    a = 0
    b = n

    while not(next_card):
        next_index = (a+b)//2

        if list1[next_index] == i:
            print(1, end=' ')
            next_card = True

        elif a == b:
            print(0, end=' ')
            next_card = True

        elif list1[next_index] > i:
            b = next_index

        elif list1[next_index] < i:
            a = next_index + 1
