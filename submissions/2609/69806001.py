a,b = map(int, input().split())
c = []

if a >= b: min = b
else: min = a

end = 0
while True:
  if end == 1:
    break
  if a == 1 or b == 1:
    break
  for i in range(2, min+1):
    if a%(i) == 0 and b%(i) == 0:
      c.append(i)
      a = int(a/i)
      b = int(b/i)
      break
    if i == min:
      end = 1

sum = 1
for i in c:
  sum = sum*i

print(sum)
print(sum*a*b)