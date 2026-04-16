#1085
x,y,w,h = list(map(int,input().split()))
n = [x, y, w-x, h-y]
print(min(n))