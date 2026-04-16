for i in range(int(input())):
    sum = 0
    sum += int(input())
    for j in range(int(input())):
        b,c = map(int, input().split())
        sum += b*c
    print(sum)