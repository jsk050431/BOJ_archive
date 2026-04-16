a = []
for i in range(26):
    a.append(0)
    
for j in input():
    if ord(j)>=97:
        a[ord(j)-97] += 1
    else:
        a[ord(j)-65] += 1
        
count = 0
for k in range(len(a)):
    if a[k] == max(a):
        count += 1
        
if count > 1:
    print('?')
else:
    print(chr(a.index(max(a))+65))