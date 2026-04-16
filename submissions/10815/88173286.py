import sys
n = int(input())
list1 = sorted(list(map(int, sys.stdin.readline().rstrip().split())))
m = int(input())
list2 = list(map(int, sys.stdin.readline().rstrip().split()))

for i in list2:
    
    if i in list1:
        print(1, end=' ')
    else:
        print(0, end=' ')