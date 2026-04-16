import queue
a = queue.Queue()

n = int(input())
for i in range(n):
  a.put(i+1)

for j in range(n-1):
  a.get()
  a.put(a.get())
print(a.queue[0])