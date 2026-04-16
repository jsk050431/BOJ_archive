import sys
input = sys.stdin.readline

list = set()
no = []
a,b = map(int, input().split())

for i in range(a):
    list.add(input().strip())

for j in range(b):
    name = input().strip()
    if name in list:
        no.append(name)

name = sorted(name)
print(len(no))
for k in no:
    print(k)