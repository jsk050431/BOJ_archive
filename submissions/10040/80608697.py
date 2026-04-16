N, M = map(int, input().split())
A = []
B = []
C = []
for i in range(N):
    A.append(int(input()))
for j in range(M):
    B.append(int(input()))
for i in range(N):
    C.append(0)
for j in range(M):
    for i in range(N):
        if A[i] <= B[j]:
            C[i] += 1
            break
print(C.index(max(C)) + 1)