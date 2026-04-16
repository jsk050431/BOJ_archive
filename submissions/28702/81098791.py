def fb(i):
  a = i%3
  b = i%5
  if a == 0 and b == 0: return 'FizzBuzz'
  elif a == 0 and b != 0: return 'Fizz'
  elif a != 0 and b == 0: return 'Buzz'
  else: return str(i)

from collections import deque
deque1 = deque([])
for i in range(3):
  deque1.append(input())

deque2 = deque(['1','2','Fizz'])

n = 4
while True:
  deque2.rotate(-1)
  deque2[2] = fb(n)
  if deque1 == deque2:
    print(fb(n+1))
    break
  n += 1