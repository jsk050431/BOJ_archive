import sys
input = sys.stdin.readline

n_arr, n_test = map(int, input().split())
arr = list(map(int, input().split()))

for i in range(n_test):
    start, end = map(int, input().split())
    arr2 = arr[start-1 : end]
    print(sum(arr2))