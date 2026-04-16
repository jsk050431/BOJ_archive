import sys

dif = []
n = int(sys.stdin.readline())
for i in range(n):
    dif.append(int(sys.stdin.readline()))

discard = round(n*15/100)
dif.sort()
del(dif[n-discard : n])
del(dif[0 : discard])
print(round(sum(dif)/len(dif)))