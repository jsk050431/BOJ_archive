n = int(input())
n2 = n/10**(len(str(n))-1)
if n2-int(n2) < 0.5:
    n2 = int(n2)
else:
    n2 = int(n2)+1
print(n2 * 10**(len(str(n))-1))