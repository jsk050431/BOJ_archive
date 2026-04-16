w = list(input())

v = []
for i in range(1, len(w)-1):
  for j in range(i+1, len(w)):
    a = w[:i]
    b = w[i:j]
    c = w[j:]
    a.reverse()
    b.reverse()
    c.reverse()
    d.append(''.join(a+b+c))
    
print(min(d))